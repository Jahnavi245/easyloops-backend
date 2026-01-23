from fastapi import APIRouter

router = APIRouter()

@router.get("/questions")
def get_questions(concept_id: int):
    return [
        {
            "id": 1,
            "concept_id": concept_id,
            "question": "What is a variable?",
            "options": ["Loop", "Storage", "Function", "Class"],
            "answer": "Storage"
        },
        {
            "id": 2,
            "concept_id": concept_id,
            "question": "Which keyword creates a variable in Python?",
            "options": ["var", "let", "=", "def"],
            "answer": "="
        }
    ]
