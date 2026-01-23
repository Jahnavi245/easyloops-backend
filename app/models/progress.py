from sqlalchemy import Column, Integer, String
from app.database import Base

class Progress(Base):
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    question_id = Column(Integer)
    selected = Column(String)
    is_correct = Column(Integer)
