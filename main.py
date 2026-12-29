from fastapi import FastAPI
from .database import engine, Base
from .routers import notes

Base.metadata.create_all(bind=engine)   # создаст notes.db при старте

app = FastAPI(title="Notes API", version="1.0.0")
app.include_router(notes.router)


@app.get("/")
def root():
    return {"message": "Notes API is running"}