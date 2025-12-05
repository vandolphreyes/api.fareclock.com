from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from models import Shift, ShiftCreate
import repositories
import services

router = APIRouter(prefix="/shifts", tags=["shifts"])

@router.post("/", response_model=Shift, status_code=201)
def create_shift(shift: ShiftCreate):
    # Validate
    duration = services.validate_shift(shift)
    
    # Create
    shift_data = shift.dict()
    shift_data['duration'] = duration
    return repositories.create_shift(shift_data)

@router.get("/", response_model=List[Shift])
def list_shifts(worker_id: Optional[str] = Query(None)):
    return repositories.list_shifts(worker_id)

@router.get("/{shift_id}", response_model=Shift)
def get_shift(shift_id: str):
    shift = repositories.get_shift(shift_id)
    if not shift:
        raise HTTPException(status_code=404, detail="Shift not found")
    return shift

@router.delete("/{shift_id}", status_code=204)
def delete_shift(shift_id: str):
    repositories.delete_shift(shift_id)
