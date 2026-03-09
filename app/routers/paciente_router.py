from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.db import SessionLocal
from models.paciente_model import Paciente
from schemas.paciente_schema import PacienteCreate
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/pacientes")
def crear_paciente(paciente: PacienteCreate, db: Session = Depends(get_db)):
    nuevo = Paciente(**paciente.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.get("/pacientes")
def listar_pacientes(db: Session = Depends(get_db)):
    return db.query(Paciente).all()

@router.delete("/pacientes/{id}")
def eliminar_paciente(id:int, db: Session = Depends(get_db)):
    paciente = db.query(Paciente).filter(Paciente.id == id).first()
    db.delete(paciente)
    db.commit()
    return {"mensaje":"Paciente eliminado"}