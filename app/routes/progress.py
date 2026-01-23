from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.database import SessionLocal
from app.models.progress import Progress

router = APIRouter()

@router.get("/progress")
def get_progress(user = Depends(get_current_user)):
    db = SessionLocal()
    records = db.query(Progress).filter(Progress.user_id == user.id).all()
    db.close()
    return records
