"""Tests for idempotent booking retries (Milestone 3)."""

from datetime import date

from sqlalchemy import text

from sunrise_booking_api import database


def _first_slot_id(client, day: date) -> int:
    response = client.get("/slots", params={"date": day.isoformat()})
    assert response.status_code == 200
    slots = response.json()["slots"]
    assert len(slots) > 0
    return slots[0]["id"]


def _booking_count_by_key(idempotency_key: str) -> int:
    with database.engine.connect() as conn:
        count = conn.execute(
            text("SELECT COUNT(*) FROM bookings WHERE idempotency_key = :k"),
            {"k": idempotency_key},
        ).scalar()
    return count


SAFETY = "5550000000"


def test_identical_sequential_retry(client):
    day = date(2026, 8, 1)
    slot_id = _first_slot_id(client, day)
    payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": SAFETY,
    }
    headers = {"Idempotency-Key": "k-idem-1"}
    first = client.post("/bookings", json=payload, headers=headers)
    assert first.status_code == 201
    original = first.json()

    second = client.post("/bookings", json=payload, headers=headers)
    assert second.status_code == 200
    assert second.json() == original

    # Exactly one booking record for the key.
    assert _booking_count_by_key("k-idem-1") == 1


def test_same_key_with_changed_payload_conflict(client):
    day = date(2026, 8, 2)
    slot_id = _first_slot_id(client, day)
    first_payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": SAFETY,
    }
    headers = {"Idempotency-Key": "k-idem-2"}
    first = client.post("/bookings", json=first_payload, headers=headers)
    assert first.status_code == 201

    changed_payload = dict(first_payload, customer_name="Rahul")
    second = client.post("/bookings", json=changed_payload, headers=headers)
    assert second.status_code == 409
    assert second.json()["error"]["code"] == "CONFLICT"


def test_cancellation_then_rebooking_with_new_key(client):
    day = date(2026, 8, 4)
    slot_id = _first_slot_id(client, day)
    first_payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": SAFETY,
    }
    first = client.post(
        "/bookings", json=first_payload, headers={"Idempotency-Key": "k-idem-cancel-1"}
    )
    assert first.status_code == 201
    booking_id = first.json()["id"]
    cancelled = client.delete(f"/bookings/{booking_id}")
    assert cancelled.status_code == 200

    # Rebooking the released slot with a new idempotency key.
    second_payload = {
        "slot_id": slot_id,
        "service": "FRIDGE",
        "customer_name": "Rahul",
        "phone": "5550000001",
    }
    second = client.post(
        "/bookings", json=second_payload, headers={"Idempotency-Key": "k-idem-cancel-2"}
    )
    assert second.status_code == 201
    assert second.json()["id"] != booking_id
    assert second.json()["status"] == "confirmed"
