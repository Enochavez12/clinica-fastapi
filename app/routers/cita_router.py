from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.db import SessionLocal
from models.cita_model import Cita
from schemas.cita_schema import CitaCreate

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/citas")
def crear_cita(cita: CitaCreate, db: Session = Depends(get_db)):
    nueva = Cita(**cita.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@router.get("/citas")
def listar_citas(db: Session = Depends(get_db)):
    return db.query(Cita).all()