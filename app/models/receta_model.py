from sqlalchemy import Column, Integer, String, ForeignKey
from config.db import Base

class Receta(Base):
    __tablename__ = "recetas"

    id = Column(Integer, primary_key=True, index=True)
    medicamento = Column(String(100))
    dosis = Column(String(50))
    duracion = Column(String(50))

    cita_id = Column(Integer, ForeignKey("citas.id"))