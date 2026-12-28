"""Concurrency tests: same slot with different keys, and same key."""

from concurrent.futures import ThreadPoolExecutor
from datetime import date

from fastapi.testclient import TestClient

from sunrise_booking_api.main import app


def _first_slot_id(client, day: date) -> int:
    response = client.get("/slots", params={"date": day.isoformat()})
    assert response.status_code == 200
    slots = response.json()["slots"]
    assert len(slots) > 0
    return slots[0]["id"]


def test_twenty_concurrent_requests_one_winner(client):
    """20 requests with different keys competing for one slot."""
    day = date(2026, 5, 1)
    slot_id = _first_slot_id(client, day)

    def attempt(i: int) -> int:
        with TestClient(app) as c:
            payload = {
                "slot_id": slot_id,
                "service": "AC",
                "customer_name": f"Customer {i}",
                "phone": "5550000000",
            }
            return c.post(
                "/bookings", json=payload, headers={"Idempotency-Key": f"k-slot-{i}"}
            ).status_code

    with ThreadPoolExecutor(max_workers=20) as executor:
        codes = list(executor.map(attempt, range(20)))

    # Exactly one winner; all others conflict (slot already booked).
    assert codes.count(201) == 1
    assert codes.count(409) == 19


def test_twenty_concurrent_requests_same_key(client):
    """20 identical requests sharing one idempotency key."""
    day = date(2026, 5, 2)
    slot_id = _first_slot_id(client, day)
    payload = {
        "slot_id": slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": "5550000000",
    }
    headers = {"Idempotency-Key": "k-idem-conc-2"}

    def attempt(_):
        with TestClient(app) as c:
            return c.post("/bookings", json=payload, headers=headers)

    with ThreadPoolExecutor(max_workers=20) as executor:
        responses = list(executor.map(attempt, range(20)))

    codes = [r.status_code for r in responses]
    assert codes.count(201) == 1
    assert codes.count(200) == 19
    ids = {r.json()["id"] for r in responses}
    assert len(ids) == 1
