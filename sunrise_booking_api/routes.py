"""API routes for slots and bookings (Milestone 3: idempotency)."""

import hashlib
import json
from datetime import date, datetime, timezone
from typing import Any, Dict, Literal, Optional, Tuple
from uuid import uuid4

from fastapi import APIRouter, Header, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from . import schedule
from .database import SessionLocal
from .models import Booking, Slot, utc_now

router = APIRouter()

# Supported services (spec section 4).
ServiceName = Literal["AC", "FRIDGE", "WASHING_MACHINE", "GEYSER"]


class BookingCreate(BaseModel):
    """Payload for POST /bookings."""

    slot_id: int
    service: ServiceName
    customer_name: str = Field(min_length=1)
    phone: str = Field(min_length=1)


def _isoformat(value: Optional[datetime]) -> Optional[str]:
    """Format a timestamp consistently for API responses.

    Timestamps loaded from SQLite are naive; timestamps created in this
    process may carry a UTC offset. Normalize to naive UTC so that a
    booking and its idempotent replay serialize identically.
    """
    if value is None:
        return None
    if value.tzinfo is not None:
        value = value.astimezone(timezone.utc).replace(tzinfo=None)
    return value.isoformat()


def _booking_payload(booking: Booking) -> Dict[str, Any]:
    return {
        "id": booking.id,
        "slot_id": booking.slot_id,
        "service": booking.service,
        "customer_name": booking.customer_name,
        "phone": booking.phone,
        "status": booking.status,
        "idempotency_key": booking.idempotency_key,
        "request_fingerprint": booking.request_fingerprint,
        "created_at": _isoformat(booking.created_at),
        "cancelled_at": _isoformat(booking.cancelled_at),
    }


def _slot_payload(slot: Slot) -> Dict[str, Any]:
    return {
        "id": slot.id,
        "date": slot.date.isoformat(),
        "start_time": slot.start_time.isoformat(),
        "end_time": slot.end_time.isoformat(),
        "available": True,
    }


def _occupied_slot_ids(session: Session) -> set:
    return {
        row[0]
        for row in session.query(Booking.slot_id).filter(
            Booking.status == "confirmed"
        )
    }


def _request_fingerprint(payload: BookingCreate) -> str:
    """Deterministic fingerprint of the booking request payload."""
    canonical = json.dumps(
        {
            "slot_id": payload.slot_id,
            "service": payload.service,
            "customer_name": payload.customer_name,
            "phone": payload.phone,
        },
        sort_keys=True,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _replay(
    session: Session, idempotency_key: str, fingerprint: str
) -> Optional[Tuple[Dict[str, Any], bool]]:
    """Return the idempotent replay for this key, if one exists.

    Returns ``None`` if the key is unused. Raises HTTP 409 if the key
    is already used with a different payload.
    """
    existing = (
        session.query(Booking)
        .filter_by(idempotency_key=idempotency_key)
        .first()
    )
    if existing is None:
        return None
    if existing.request_fingerprint != fingerprint:
        raise HTTPException(
            status_code=409,
            detail="Idempotency key reused with a different payload",
        )
    return _booking_payload(existing), False


@router.get("/slots")
def list_slots(date: date = Query(...)) -> Dict[str, Any]:
    """List the available (not booked) slots for a date."""
    with SessionLocal() as session:
        slots = schedule.ensure_date_slots(session, date)
        occupied = _occupied_slot_ids(session)
    available = [slot for slot in slots if slot.id not in occupied]
    return {
        "date": date.isoformat(),
        "slots": [_slot_payload(slot) for slot in available],
    }


def get_or_create_booking(
    payload: BookingCreate, idempotency_key: str
) -> Tuple[Dict[str, Any], bool]:
    """Return ``(response_body, created)`` for a booking request.

    - First request for a key: creates the booking (``created`` is True).
    - Repeated request with the same key and identical payload: returns
      the original booking (``created`` is False).
    - Same key with a different payload: conflict (HTTP 409).
    - Slot already booked: conflict (HTTP 409).
    - Unknown slot: HTTP 404.
    """
    if not idempotency_key:
        raise HTTPException(
            status_code=422, detail="Idempotency-Key header is required"
        )
    fingerprint = _request_fingerprint(payload)
    session = SessionLocal()
    try:
        try:
            with session.begin():
                # Idempotent replay (also covers concurrent retries
                # that lost the race).
                replay = _replay(session, idempotency_key, fingerprint)
                if replay is not None:
                    return replay

                slot = session.get(Slot, payload.slot_id)
                if slot is None:
                    raise HTTPException(
                        status_code=404, detail="Slot not found"
                    )
                occupied = (
                    session.query(Booking)
                    .filter(
                        Booking.slot_id == slot.id,
                        Booking.status == "confirmed",
                    )
                    .first()
                )
                if occupied is not None:
                    # A concurrent identical request may have won
                    # while we were checking.
                    replay = _replay(session, idempotency_key, fingerprint)
                    if replay is not None:
                        return replay
                    raise HTTPException(
                        status_code=409, detail="Slot is already booked"
                    )
                booking = Booking(
                    slot_id=slot.id,
                    service=payload.service,
                    customer_name=payload.customer_name,
                    phone=payload.phone,
                    status="confirmed",
                    idempotency_key=idempotency_key,
                    request_fingerprint=fingerprint,
                )
                session.add(booking)
                session.flush()
                # Build the response while the instance is still
                # bound to the session.
                return _booking_payload(booking), True
        except IntegrityError:
            # A concurrent request won: either the idempotency key is
            # already taken (identical retry) or the slot is taken
            # (different keys competing for one slot).
            replay = _replay(session, idempotency_key, fingerprint)
            if replay is not None:
                return replay
            raise HTTPException(
                status_code=409, detail="Slot is already booked"
            )
    finally:
        session.close()


@router.post("/bookings")
def create_booking(
    payload: BookingCreate,
    idempotency_key: str = Header(...),
) -> JSONResponse:
    """Create a booking, or replay an identical idempotent request."""
    body, created = get_or_create_booking(payload, idempotency_key)
    return JSONResponse(
        status_code=201 if created else 200,
        content=body,
    )


@router.delete("/bookings/{booking_id}")
def cancel_booking(booking_id: int) -> Dict[str, Any]:
    """Cancel a confirmed booking."""
    session = SessionLocal()
    try:
        with session.begin():
            booking = session.get(Booking, booking_id)
            if booking is None:
                raise HTTPException(
                    status_code=404, detail="Booking not found"
                )
            if booking.status != "confirmed":
                raise HTTPException(
                    status_code=409, detail="Booking is already cancelled"
                )
            booking.status = "cancelled"
            booking.cancelled_at = utc_now()
            result = _booking_payload(booking)
        return result
    finally:
        session.close()
