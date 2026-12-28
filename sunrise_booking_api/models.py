"""Database models for the Sunrise Repairs Booking API.

Tables:
- ``slots``: available appointment slots.
- ``bookings``: bookings (or cancellations) referencing a slot.
"""

from datetime import date, datetime, time, timezone
from typing import Optional

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Time,
    UniqueConstraint,
    text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


def utc_now() -> datetime:
    """Current UTC timestamp, used for created_at and cancelled_at."""
    return datetime.now(timezone.utc)


class Base(DeclarativeBase):
    """Base declarative class shared by all models."""


class Slot(Base):
    """A bookable appointment slot (date + time window)."""

    __tablename__ = "slots"

    __table_args__ = (
        UniqueConstraint(
            "date", "start_time", name="uq_slots_date_start_time"
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    date: Mapped[date] = mapped_column(Date, nullable=False)
    start_time: Mapped[time] = mapped_column(Time, nullable=False)
    end_time: Mapped[time] = mapped_column(Time, nullable=False)


class Booking(Base):
    """A booking, or the record left behind by a cancellation.

    Only one booking per slot may be *active* (status ``confirmed``).
    This is enforced by a SQLite partial unique index, not by application
    logic alone.
    """

    __tablename__ = "bookings"

    __table_args__ = (
        UniqueConstraint(
            "idempotency_key", name="uq_bookings_idempotency_key"
        ),
        CheckConstraint(
            "status IN ('confirmed', 'cancelled')",
            name="ck_booking_status",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    slot_id: Mapped[int] = mapped_column(
        ForeignKey("slots.id"), nullable=False
    )
    service: Mapped[str] = mapped_column(String(20), nullable=False)
    customer_name: Mapped[str] = mapped_column(String(100), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="confirmed"
    )
    idempotency_key: Mapped[str] = mapped_column(String(255), nullable=False)
    request_fingerprint: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=utc_now
    )
    cancelled_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, nullable=True
    )

    @property
    def is_active(self) -> bool:
        """True while this booking holds the slot exclusively."""
        return self.status == "confirmed"


# Enforce "at most one active booking per slot" at the database level:
# a unique index on slot_id, restricted to confirmed bookings.
Index(
    "uq_bookings_slot_id_active",
    Booking.__table__.c.slot_id,
    unique=True,
    sqlite_where=text("status = 'confirmed'"),
)
