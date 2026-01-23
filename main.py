from fastapi import FastAPI
from app.routes import concepts, questions, submit, progress, auth
from app.database import Base, engine
from app.models import progress as progress_model  # noqa: F401
from app.models import user as user_model  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(title="EasyLoops API")

app.include_router(concepts.router)
app.include_router(questions.router)
app.include_router(submit.router)
app.include_router(progress.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "EasyLoops Backend is running"}
