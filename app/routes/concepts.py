from fastapi import APIRouter
router = APIRouter()

@router.get("/concepts")
def get_concepts():
    return [
        {"id": 1, "title": "variables"},
        {"id": 2, "title": "Loops"},
        {"id": 3, "title": "Functions"},
        {"id": 4, "title": "Arrays"},
    ]