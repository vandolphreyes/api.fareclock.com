from fastapi import APIRouter, HTTPException
from models import Setting
import repositories

router = APIRouter(prefix="/settings", tags=["settings"])

@router.get("/", response_model=Setting)
def get_settings():
    return repositories.get_setting()

@router.put("/", response_model=Setting)
def update_settings(setting: Setting):
    return repositories.update_setting(setting)
