from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.db.database import Base, get_db,engine
from app import models
from app.routers import round as round_router ,auth as auth_router
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Gass API")
app.include_router(auth_router.router)
app.include_router(round_router.router)


@app.get("/")
def root():
    return {"message": "Gass API is running"}


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"database": "connected"}