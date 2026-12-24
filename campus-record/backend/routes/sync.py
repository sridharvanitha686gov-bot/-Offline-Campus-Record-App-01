from fastapi import APIRouter, HTTPException

from ..services import sync_service

router = APIRouter(prefix="/api", tags=["Sync"])


@router.get("/status")
def status():
    return sync_service.status()


@router.post("/sync")
def sync():
    raise HTTPException(503, "Supabase is not connected. Pending changes are retained.")
