from fastapi import FastAPI
from datetime import date
from enum import Enum
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Enum for credit request status
class EstadoCredito(str, Enum):
    PENDIENTE = "pendiente"
    APROBADO = "aprobado"
    RECHAZADO = "rechazado"

# Pydantic model for request validation
class SolicitudCredito(BaseModel):
    id: str = Field(..., description="ID único de la solicitud")
    usuario_id: str = Field(..., description="ID del usuario que realiza la solicitud")
    fecha: date = Field(..., description="Fecha de la solicitud (YYYY-MM-DD)")
    estado: EstadoCredito = Field(default=EstadoCredito.PENDIENTE, description)

# In-memory database (simulate a real database storage)
db_solicitudes = []

@app.post("/solicitudes-credito/", response_model=SolicitudCredito, status_code=201)
def crear_solicitud_credito(solicitud: SolicitudCredito):
    # Verify if ID already exists
    for existing_credit in db_solicitudes:
        if existing_credit.id == solicitud.id:
            raise HTTPException(
                status_code=400, 
                detail=f"Ya existe una solicitud con el ID {solicitud.id}"
            )
            
    db_solicitudes.append(solicitud)
    return solicitud

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}
