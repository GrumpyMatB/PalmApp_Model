import numpy as np
import cv2

from model.inference import predict, get_model
from model.postprocess import contar_etapas
from domain.productividad import calcular_productividad


# ===== 1. SOLO YOLO =====
def analizar_imagen(file_bytes):
    
    np_img = np.frombuffer(file_bytes, np.uint8)
    img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    results = predict(img)
    model = get_model()
    
    conteo_yolo = contar_etapas(results, model)

    return {
        "conteo_yolo": conteo_yolo
    }


# ===== 2. SOLO CÁLCULO =====
def calcular_resultado(lote, peso_ref, conteo_usuario, conteo_yolo=None):
    
    # 🔴 Validaciones
    if not lote:
        return {"error": "El lote es obligatorio"}
    
    if peso_ref <= 0:
        return {"error": "El peso de referencia debe ser mayor a 0"}
    
    for k, v in conteo_usuario.items():
        if v < 0:
            return {"error": f"{k} no puede ser negativo"}

    # 🧠 cálculo
    productividad = calcular_productividad(conteo_usuario, peso_ref)

    # 🔍 comparación opcional
    diferencias = {}
    if conteo_yolo:
        for k in conteo_usuario:
            diff = abs(conteo_usuario[k] - conteo_yolo.get(k, 0))
            if diff > 2:
                diferencias[k] = diff

    return {
        "lote": lote,
        "conteo_final": conteo_usuario,
        "conteo_yolo": conteo_yolo,
        "productividad": productividad,
        "validaciones": {
            "diferencias_detectadas": len(diferencias) > 0,
            "detalle": diferencias
        }
    }