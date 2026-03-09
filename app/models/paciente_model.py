from sqlalchemy import Column, Integer, String
from config.db import Base

class Paciente(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    edad = Column(Integer)
    telefono = Column(String(20))