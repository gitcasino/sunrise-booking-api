"""Tests for database initialization and constraints."""

from datetime import date, time

import pytest
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from sunrise_booking_api import database, models


def test_tables_created(client):
    with database.engine.connect() as conn:
        names = conn.execute(
            text("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")
        ).scalars().all()
    assert "slots" in names
    assert "bookings" in names


def test_partial_unique_index_on_confirmed_bookings(client):
    with database.engine.connect() as conn:
        row = conn.execute(
            text(
                "SELECT sql FROM sqlite_master "
                "WHERE name = 'uq_bookings_slot_id_active'"
            )
        ).fetchone()
    assert row is not None, "partial unique index on slot_id was not created"
    sql = row[0]
    # Partial index: only enforced for rows whose status is 'confirmed'.
    assert "CREATE UNIQUE INDEX" in sql
    assert "ON bookings (slot_id)" in sql
    assert "WHERE status = 'confirmed'" in sql


def _add_slot(session, day: date) -> models.Slot:
    slot = models.Slot(
        date=day,
        start_time=time(9, 0),
        end_time=time(10, 0),
    )
    session.add(slot)
    session.commit()
    return slot


def test_only_one_active_booking_per_slot(client):
    session = database.SessionLocal()
    try:
        slot = _add_slot(session, date(2026, 1, 5))

        first = models.Booking(
            slot_id=slot.id,
            service="AC",
            customer_name="Asha",
            phone="5550000001",
            idempotency_key="k1",
            request_fingerprint="f1",
        )
        session.add(first)
        session.commit()

        # A second confirmed booking for the same slot must fail.
        second = models.Booking(
            slot_id=slot.id,
            service="FRIDGE",
            customer_name="Rahul",
            phone="5550000002",
            idempotency_key="k2",
            request_fingerprint="f2",
        )
        session.add(second)
        with pytest.raises(IntegrityError):
            session.commit()
        session.rollback()

        # A cancelled booking does not occupy the slot.
        cancelled = models.Booking(
            slot_id=slot.id,
            service="WASHING_MACHINE",
            customer_name="Neha",
            phone="5550000003",
            status="cancelled",
            idempotency_key="k3",
            request_fingerprint="f3",
            cancelled_at=models.utc_now(),
        )
        session.add(cancelled)
        session.commit()
    finally:
        session.close()


def test_idempotency_key_is_unique(client):
    session = database.SessionLocal()
    try:
        slot = _add_slot(session, date(2026, 1, 6))
        booking = models.Booking(
            slot_id=slot.id,
            service="GEYSER",
            customer_name="Asha",
            phone="5550000001",
            idempotency_key="dup-key",
            request_fingerprint="f1",
        )
        session.add(booking)
        session.commit()

        duplicate = models.Booking(
            slot_id=slot.id,
            service="GEYSER",
            customer_name="Other",
            phone="5550000009",
            idempotency_key="dup-key",
            request_fingerprint="f2",
        )
        session.add(duplicate)
        with pytest.raises(IntegrityError):
            session.commit()
        session.rollback()
    finally:
        session.close()


def test_foreign_keys_are_enforced(client):
    with database.engine.connect() as conn:
        value = conn.execute(text("PRAGMA foreign_keys")).scalar()
    assert value == 1

    session = database.SessionLocal()
    try:
        booking = models.Booking(
            slot_id=99999,  # no such slot
            service="AC",
            customer_name="Asha",
            phone="5550000001",
            idempotency_key="fk-key",
            request_fingerprint="f1",
        )
        session.add(booking)
        with pytest.raises(IntegrityError):
            session.commit()
        session.rollback()
    finally:
        session.close()
