"""Tests for POST /bookings (Idempotency-Key required) and DELETE."""

from datetime import date


def _first_slot_id(client, day: date) -> int:
    response = client.get("/slots", params={"date": day.isoformat()})
    assert response.status_code == 200
    slots = response.json()["slots"]
    assert len(slots) > 0
    return slots[0]["id"]


def _post(client, payload, idempotency_key):
    return client.post(
        "/bookings", json=payload, headers={"Idempotency-Key": idempotency_key}
    )


def test_create_booking_returns_201(client):
    day = date(2026, 7, 1)
    slot_id = _first_slot_id(client, day)
    payload = {
        "slot_id": slot_id,
        "service": "FRIDGE",
        "customer_name": "Rahul",
        "phone": "5550000000",
    }
    response = _post(client, payload, "k-create-1")
    assert response.status_code == 201
    body = response.json()
    assert body["status"] == "confirmed"
    assert body["service"] == "FRIDGE"
    assert body["slot_id"] == slot_id
    assert body["idempotency_key"]
    assert body["request_fingerprint"]


def test_missing_idempotency_key_returns_422(client):
    day = date(2026, 7, 2)
    slot_id = _first_slot_id(client, day)
    payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": "5550000000",
    }
    response = client.post("/bookings", json=payload)
    assert response.status_code == 422
    assert "error" in response.json()


def test_occupied_slot_rejected_with_409(client):
    day = date(2026, 7, 3)
    slot_id = _first_slot_id(client, day)
    first_payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": "5550000000",
    }
    first = _post(client, first_payload, "k-occ-1")
    assert first.status_code == 201
    second_payload = {
        "slot_id": slot_id,
        "service": "FRIDGE",
        "customer_name": "Rahul",
        "phone": "5550000001",
    }
    second = _post(client, second_payload, "k-occ-2")
    assert second.status_code == 409
    assert second.json()["error"]["code"] == "CONFLICT"


def test_unknown_slot_returns_404(client):
    payload = {
        "slot_id": 999999,
        "service": "AC",
        "customer_name": "Asha",
        "phone": "5550000000",
    }
    response = _post(client, payload, "k-unknown-1")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "NOT_FOUND"


def test_invalid_payload_returns_422(client):
    day = date(2026, 7, 4)
    slot_id = _first_slot_id(client, day)
    # missing phone
    response = client.post(
        "/bookings",
        json={"slot_id": slot_id, "service": "AC", "customer_name": "Asha"},
        headers={"Idempotency-Key": "k-invalid-1"},
    )
    assert response.status_code == 422
    # unsupported service
    response = _post(
        client,
        {"slot_id": slot_id, "service": "PLUMBING", "customer_name": "A", "phone": "1"},
        "k-invalid-2",
    )
    assert response.status_code == 422
    # slot_id is not an integer
    response = _post(
        client,
        {"slot_id": "abc", "service": "AC", "customer_name": "A", "phone": "1"},
        "k-invalid-3",
    )
    assert response.status_code == 422


def test_cancel_booking(client):
    day = date(2026, 7, 5)
    slot_id = _first_slot_id(client, day)
    payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": "5550000000",
    }
    booking = _post(client, payload, "k-cancel-1")
    assert booking.status_code == 201
    booking_id = booking.json()["id"]

    response = client.delete(f"/bookings/{booking_id}")
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == booking_id
    assert body["status"] == "cancelled"
    assert body["cancelled_at"] is not None

    # Cancelling again is a conflict.
    again = client.delete(f"/bookings/{booking_id}")
    assert again.status_code == 409

    # Unknown booking.
    missing = client.delete("/bookings/999999")
    assert missing.status_code == 404


def test_rebook_after_cancellation(client):
    day = date(2026, 7, 6)
    slot_id = _first_slot_id(client, day)
    first_payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": "5550000000",
    }
    first = _post(client, first_payload, "k-rebook-1")
    assert first.status_code == 201
    booking_id = first.json()["id"]
    cancelled = client.delete(f"/bookings/{booking_id}")
    assert cancelled.status_code == 200

    # The slot is released: it can be booked again (new idempotency key).
    second_payload = {
        "slot_id": slot_id,
        "service": "FRIDGE",
        "customer_name": "Rahul",
        "phone": "5550000001",
    }
    second = _post(client, second_payload, "k-rebook-2")
    assert second.status_code == 201
    assert second.json()["id"] != booking_id
    assert second.json()["slot_id"] == slot_id
