from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime

class Setting(BaseModel):
    preferred_timezone: str = "UTC"

class Worker(BaseModel):
    id: Optional[str] = None
    name: str

class ShiftBase(BaseModel):
    worker_id: str
    start_datetime: datetime
    end_datetime: datetime

    @validator('start_datetime', 'end_datetime')
    def ensure_tz_aware(cls, v):
        if v.tzinfo is None:
            raise ValueError("Datetime must be timezone aware")
        return v

class ShiftCreate(ShiftBase):
    pass

class Shift(ShiftBase):
    id: Optional[str] = None
    duration: float

class ShiftUpdate(BaseModel):
    worker_id: Optional[str] = None
    start_datetime: Optional[datetime] = None
    end_datetime: Optional[datetime] = None
