"""Fixed daily appointment schedule and slot bootstrap helpers."""

from datetime import date, time
from typing import List

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .models import Slot

# Simple fixed daily schedule: nine 1-hour slots, 09:00 to 18:00.
DAILY_SLOT_TIMES = [
    (time(9, 0), time(10, 0)),
    (time(10, 0), time(11, 0)),
    (time(11, 0), time(12, 0)),
    (time(12, 0), time(13, 0)),
    (time(13, 0), time(14, 0)),
    (time(14, 0), time(15, 0)),
    (time(15, 0), time(16, 0)),
    (time(16, 0), time(17, 0)),
    (time(17, 0), time(18, 0)),
]


def ensure_date_slots(session: Session, day: date) -> List[Slot]:
    """Create any missing schedule slots for ``day``.

    Safe to call repeatedly: existing slots are left untouched. The
    unique constraint on (date, start_time) also protects against two
    concurrent bootstraps of the same date.
    """
    existing = {
        slot.start_time
        for slot in session.query(Slot).filter(Slot.date == day).all()
    }
    for start, end in DAILY_SLOT_TIMES:
        if start not in existing:
            session.add(Slot(date=day, start_time=start, end_time=end))
    try:
        session.commit()
    except IntegrityError:
        # Another request created the same slots concurrently.
        session.rollback()
    return (
        session.query(Slot)
        .filter(Slot.date == day)
        .order_by(Slot.start_time)
        .all()
    )
