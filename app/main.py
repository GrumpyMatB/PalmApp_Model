from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from services.palm_service import analizar_imagen, calcular_resultado

app = FastAPI()

# ===== Schema para /calcular =====
class Conteo(BaseModel):
    etapa_1: int = 0
    etapa_2: int = 0
    etapa_3: int = 0

class CalculoInput(BaseModel):
    lote: str
    peso_ref: float
    conteo: Conteo
    conteo_yolo: Conteo | None = None


# ===== Endpoint 1 =====
@app.post("/analizar_imagen")
async def analizar(file: UploadFile = File(...)):
    contents = await file.read()
    return analizar_imagen(contents)


# ===== Endpoint 2 =====
@app.post("/calcular")
async def calcular(data: CalculoInput):
    
    conteo_usuario = data.conteo.dict()
    conteo_yolo = data.conteo_yolo.dict() if data.conteo_yolo else None

    return calcular_resultado(
        data.lote,
        data.peso_ref,
        conteo_usuario,
        conteo_yolo
    )