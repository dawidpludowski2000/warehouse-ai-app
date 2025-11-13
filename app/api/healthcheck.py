# Endpoint kontrolny do sprawdzania, czy aplikacja ma połączenie z bazą danych.
# Wykorzystywany np. przez load balancer, Dockera, CI/CD, itp.

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.session import get_db


router = APIRouter()

@router.get("/healthcheck")
def healthcheck(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))   # Prosty test zapytania do bazy, "SELECT 1" sprawdza, czy baza odpowiedziała
        return {"status": "ok"}
    except Exception:
        return {"status": "database error"}