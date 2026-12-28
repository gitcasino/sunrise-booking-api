"""Tests for GET /slots (Milestone 2/3)."""

from datetime import date


def test_list_slots_creates_schedule(client):
    day = date(2026, 3, 2)
    response = client.get("/slots", params={"date": day.isoformat()})
    assert response.status_code == 200
    data = response.json()
    assert data["date"] == "2026-03-02"
    # Fixed daily schedule: nine 1-hour slots, 09:00-18:00.
    assert len(data["slots"]) == 9
    for slot in data["slots"]:
        assert slot["date"] == "2026-03-02"
        assert slot["available"] is True
    assert data["slots"][0]["start_time"] == "09:00:00"
    assert data["slots"][-1]["end_time"] == "18:00:00"


def test_list_slots_is_idempotent(client):
    day = date(2026, 3, 3)
    first = client.get("/slots", params={"date": day.isoformat()})
    second = client.get("/slots", params={"date": day.isoformat()})
    assert first.status_code == 200
    assert second.status_code == 200
    assert len(first.json()["slots"]) == 9
    assert len(second.json()["slots"]) == 9


def test_list_slots_invalid_date_returns_422(client):
    response = client.get("/slots", params={"date": "2026-02-30"})
    assert response.status_code == 422
    assert "error" in response.json()


def test_list_slots_missing_date_returns_422(client):
    response = client.get("/slots")
    assert response.status_code == 422
    assert "error" in response.json()


def test_list_slots_excludes_booked_slots(client):
    day = date(2026, 6, 1)
    response = client.get("/slots", params={"date": day.isoformat()})
    assert response.status_code == 200
    slots = response.json()["slots"]
    assert len(slots) > 0
    booked_slot_id = slots[0]["id"]

    payload = {
        "slot_id": booked_slot_id,
        "service": "AC",
        "customer_name": "Asha",
        "phone": "5550000000",
    }
    booking = client.post(
        "/bookings", json=payload, headers={"Idempotency-Key": "k-slots-1"}
    )
    assert booking.status_code == 201

    state = client.get("/slots", params={"date": day.isoformat()}).json()
    ids = [slot["id"] for slot in state["slots"]]
    assert booked_slot_id not in ids
    assert len(ids) == len(slots) - 1
