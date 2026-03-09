from pydantic import BaseModel

class CitaCreate(BaseModel):
    paciente_id: int
    doctor: str
    fecha: str
    seguimiento: str