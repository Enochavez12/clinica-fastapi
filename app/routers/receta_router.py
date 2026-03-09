from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from config.db import SessionLocal
from models.receta_model import Receta
from schemas.receta_schema import RecetaCreate

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/recetas")
def crear_receta(receta: RecetaCreate, db: Session = Depends(get_db)):
    nueva = Receta(**receta.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@router.get("/recetas")
def listar_recetas(db: Session = Depends(get_db)):
    return db.query(Receta).all()