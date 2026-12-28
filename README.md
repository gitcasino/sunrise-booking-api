# Sunrise Repairs Booking API

## Overview

REST API for managing home-repair appointments (see `spec.md`). The project
uses FastAPI + SQLite + SQLAlchemy + Pydantic. It implements the three
API actions: listing available slots for a date, creating bookings
(including idempotent retries), and cancelling bookings.

## Technology stack

- Python 3.14
- FastAPI
- Uvicorn (ASGI server)
- SQLAlchemy (ORM, SQLite dialect)
- Pydantic
- Pytest (test suite)

## Project structure

```
sunrise_booking_api/   application package
  main.py              FastAPI app, lifespan (DB init), GET /health,
                       consistent JSON error responses
  database.py          engine, session factory, init_db()
  models.py            Slot, Booking models + constraints
  routes.py            GET /slots, POST /bookings, DELETE /bookings/{id}
  schedule.py          fixed daily schedule + slot bootstrap
tests/                 pytest suite (uses a temporary database)
uv.lock              pinned dependencies (uv lock)
```

## Installation and execution

```bash
uv sync

# start the server (database defaults to ./sunrise_booking.db)
uv run uvicorn sunrise_booking_api.main:app --reload

# run the tests (uses a temporary database via tests/conftest.py)
uv run pytest -q
```

Dependencies are declared in `pyproject.toml` and locked in `uv.lock`;
`uv sync` creates the `.venv` managed by uv.

To use a different database file, set the `DATABASE_PATH` environment
variable before starting the app.

Database path resolution: `DATABASE_PATH` if set, otherwise
`sunrise_booking.db` in the current working directory.

## Endpoints

- `GET /health` → `{"status": "ok"}`
- `GET /slots?date=YYYY-MM-DD` → list the available (not booked) slots for
  a date. Missing dates are created from a fixed daily schedule (nine
  1-hour slots, 09:00–18:00).
- `POST /bookings` → create a confirmed booking (201). Supported services:
  `AC`, `FRIDGE`, `WASHING_MACHINE`, `GEYSER`. Requires the
  `Idempotency-Key` request header; identical retries return the original
  booking (200), key reuse with a different payload is a 409.
- `DELETE /bookings/{booking_id}` → cancel a confirmed booking (200).

All error responses use a consistent JSON body:

```json
{"error": {"code": "CONFLICT", "message": "Slot is already booked"}}
```

### Example: list slots for a date

```bash
curl "http://127.0.0.1:8000/slots?date=2026-12-01"
```

```json
{"date":"2026-12-01","slots":[{"id":1,"date":"2026-12-01","start_time":"09:00:00","end_time":"10:00:00","available":true},{"id":2,"date":"2026-12-01","start_time":"10:00:00","end_time":"11:00:00","available":true}, ...]}
```

Booked slots are excluded from this list.

### Example: create a booking

`POST /bookings` requires an `Idempotency-Key` request header. The first
request creates the booking (HTTP 201); repeating it with the same key
and identical payload returns the original booking (HTTP 200).

```bash
curl -X POST "http://127.0.0.1:8000/bookings" -H "Content-Type: application/json" \
  -H "Idempotency-Key: my-key" \
  -d '{"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000"}'
```

```json
{"id":1,"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000","status":"confirmed","idempotency_key":"my-key","request_fingerprint":"...","created_at":"...","cancelled_at":null}
```

Reusing the same key with a different payload returns `409`:

```json
{"error":{"code":"CONFLICT","message":"Idempotency key reused with a different payload"}}
```

A second booking for the same slot (different key) returns `409` with
`{"error":{"code":"CONFLICT","message":"Slot is already booked"}}`.

### Example: cancel a booking

```bash
curl -X DELETE "http://127.0.0.1:8000/bookings/1"
```

```json
{"id":1,"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000","status":"cancelled","idempotency_key":"...","request_fingerprint":"...","created_at":"...","cancelled_at":"..."}
```

Cancelling an already-cancelled booking returns `409`;
cancelling an unknown booking returns `404`.

## Database constraints implemented

- `slots` table: `id` (PK), `date`, `start_time`, `end_time`, plus
  `UNIQUE (date, start_time)` (schedule rows cannot duplicate).
- `bookings` table: `id` (PK), `slot_id` (FK → `slots.id`),
  `service`, `customer_name`, `phone`, `status`
  (`confirmed` or `cancelled`, enforced by a CHECK constraint),
  `idempotency_key` (UNIQUE), `request_fingerprint`,
  `created_at`, `cancelled_at`.
- Partial unique index `uq_bookings_slot_id_active` on `slot_id`
  (`UNIQUE ... WHERE status = 'confirmed'`), so a slot can have at most
  one confirmed booking.
- Foreign keys are enforced: connections enable
  `PRAGMA foreign_keys = ON`.

## Known limitations and omitted features

- Idempotency is key-based only: the `Idempotency-Key` header is required,
  identical retries return the original booking (HTTP 200), and reusing a
  key with a different payload is a 409. The fingerprint is stored for
  audit/replay comparison.
- The daily schedule is fixed (nine 1-hour slots, 09:00–18:00); slot
  availability is derived from active bookings and only available slots
  are listed.
- No frontend, authentication, payments, notifications, admin dashboard,
  or deployment infrastructure.

## Submission documentation

### Actual time spent

- TODO: record the actual time spent on this project.

### AI disclosure

This project was planned, implemented, debugged, and documented with the
assistance of AI tools. The following tools were used:

- ChatGPT: assistance with planning, code structure, debugging, and
  documentation.
- OpenCode: assistance with editing files, running tests, and inspecting
  results.

The AI tools generated parts of the code, tests, and documentation; no
AI tool independently verified the work. All changes were reviewed
against `spec.md` and the test suite.

### Demonstration recording

- TODO: link to the demonstration recording.
