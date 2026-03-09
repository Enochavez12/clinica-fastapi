from pydantic import BaseModel

class PacienteCreate(BaseModel):
    nombre: str
    edad: int
    telefono: str

class PacienteResponse(PacienteCreate):
    id: int

    class Config:
        from_attributes = True