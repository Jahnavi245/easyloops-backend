from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.database import SessionLocal
from app.models.progress import Progress
from pydantic import BaseModel

router = APIRouter()

class AnswerRequest(BaseModel):
    question_id: int
    selected: str

@router.post("/submit-answer")
def submit_answer(
    data: AnswerRequest,
    user = Depends(get_current_user)
):
    correct_answer = "Storage"
    is_correct = data.selected == correct_answer

    db = SessionLocal()
    progress = Progress(
        user_id=user.id,
        question_id=data.question_id,
        selected=data.selected,
        is_correct=int(is_correct)
    )
    db.add(progress)
    db.commit()
    db.close()

    return {
        "question_id": data.question_id,
        "correct": is_correct
    }
