from fastapi import APIRouter, HTTPException
from typing import List
from models import Worker
import repositories

router = APIRouter(prefix="/workers", tags=["workers"])

@router.post("/", response_model=Worker, status_code=201)
def create_worker(worker: Worker):
    return repositories.create_worker(worker)

@router.get("/", response_model=List[Worker])
def list_workers():
    return repositories.list_workers()

@router.get("/{worker_id}", response_model=Worker)
def get_worker(worker_id: str):
    worker = repositories.get_worker(worker_id)
    if not worker:
        raise HTTPException(status_code=404, detail="Worker not found")
    return worker

@router.put("/{worker_id}", response_model=Worker)
def update_worker(worker_id: str, worker: Worker):
    updated = repositories.update_worker(worker_id, worker.name)
    if not updated:
        raise HTTPException(status_code=404, detail="Worker not found")
    return updated

@router.delete("/{worker_id}", status_code=204)
def delete_worker(worker_id: str):
    repositories.delete_worker(worker_id)
