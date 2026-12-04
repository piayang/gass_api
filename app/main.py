from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.db.database import Base, get_db,engine
from app import models
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Gass API")


@app.get("/")
def root():
    return {"message": "Gass API is running"}


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"database": "connected"}