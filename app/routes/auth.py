from fastapi import APIRouter
from pydantic import BaseModel
from app.database import SessionLocal
from app.models.user import User
from app.security import hash_password, verify_password
from app.jwt import create_access_token

router = APIRouter()

class UserCreate(BaseModel):
    username: str
    password: str

@router.post("/signup")
def signup(data: UserCreate):
    db = SessionLocal()
    hashed = hash_password(data.password)
    user = User(username=data.username, password=hashed)
    db.add(user)
    db.commit()
    db.close()
    return {"message": "User created"}

@router.post("/login")
def login(data: UserCreate):
    db = SessionLocal()
    user = db.query(User).filter(User.username == data.username).first()
    db.close()

    if not user or not verify_password(data.password, user.password):
        return {"error": "Invalid credentials"}
    token = create_access_token({"user_id": user.id})
    return {
        "access_token":token,
        "token_type": "bearer"
    }

    return {"message": "Login successful", "user_id": user.id}
