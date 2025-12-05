from datetime import timedelta
from fastapi import HTTPException
from models import ShiftCreate, ShiftUpdate
import repositories

def validate_shift(shift: ShiftCreate):
    # 1. Check duration <= 12 hours
    duration = (shift.end_datetime - shift.start_datetime).total_seconds() / 3600
    if duration <= 0:
        raise HTTPException(status_code=400, detail="End time must be after start time")
    if duration > 12:
        raise HTTPException(status_code=400, detail="Shift duration cannot exceed 12 hours")

    # 2. Check for overlaps
    overlaps = repositories.get_shifts_for_worker_in_range(
        shift.worker_id, shift.start_datetime, shift.end_datetime
    )
    if overlaps:
        raise HTTPException(status_code=409, detail="Shift overlaps with an existing shift")

    return duration
