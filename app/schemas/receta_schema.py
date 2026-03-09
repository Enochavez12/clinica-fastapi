from pydantic import BaseModel

class RecetaCreate(BaseModel):
    cita_id: int
    medicamento: str
    dosis: str
    duracion: str