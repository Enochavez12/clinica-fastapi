from fastapi import FastAPI
from config.db import engine, Base
from routers import paciente_router, cita_router, receta_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(paciente_router.router)
app.include_router(cita_router.router)
app.include_router(receta_router.router)