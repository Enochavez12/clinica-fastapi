from sqlalchemy import Column, Integer, String, ForeignKey
from config.db import Base

class Cita(Base):
    __tablename__ = "citas"

    id = Column(Integer, primary_key=True, index=True)
    doctor = Column(String(100))
    fecha = Column(String(50))
    seguimiento = Column(String(50))

    paciente_id = Column(Integer, ForeignKey("pacientes.id"))