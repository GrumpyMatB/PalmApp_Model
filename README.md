# PalmApp – Estimación de Productividad con YOLO + API

## Descripción

Modelo_PalmApp_v0 es un sistema que combina visión por computador e inputs del usuario para estimar la productividad de palmas de aceite.

El flujo general es:

Imagen → YOLO → Conteo automático → Usuario ajusta → Cálculo → Productividad

El modelo detecta racimos en diferentes etapas (1, 2 y 3) y el usuario puede corregir estos conteos antes de calcular la productividad estimada.


## Requisitos

Python 3.11+
GPU opcional (recomendado)

## Ejecución

Desde la raíz del proyecto:
uvicorn app.main:app --reload

Abrir en navegador:
http://127.0.0.1:8000/docs


## Enfoque del sistema

Este sistema no depende completamente de la IA.

YOLO → genera una sugerencia
Usuario → define el valor final
Backend → realiza el cálculo

Esta es una primera versión, se esperan más datos para entrenar modelo XGBoost o MLP. También se entrenará una CNN para sacar imputs de caracteristicas de las imagenes de palma.


## Endpoints

1. /analizar_imagen

Detecta racimos en la imagen usando YOLO.

Request
Método: POST
Tipo: multipart/form-data
Campo:
file: imagen

Response
{
  "conteo_yolo": {
    "etapa_1": 2,
    "etapa_2": 3,
    "etapa_3": 4
  }
}

2. /calcular

Calcula la productividad usando el conteo final. (Modificable)

Request
{
  "lote": "Lote_1",
  "peso_ref": 25,
  "conteo": {
    "etapa_1": 3,
    "etapa_2": 2,
    "etapa_3": 5
  },
  "conteo_yolo": {
    "etapa_1": 2,
    "etapa_2": 2,
    "etapa_3": 4
  }
}

Response
{
  "lote": "Lote_1",
  "conteo_final": {...},
  "conteo_yolo": {...},
  "productividad": {
    "etapa_1": 0.066,
    "etapa_2": 0.046,
    "etapa_3": 0.121,
    "total": 0.233
  },
  "validaciones": {
    "diferencias_detectadas": false
  }
}


## Modelo de cálculo

La productividad se calcula como:

Etapa 3 → castigo 3%
Etapa 2 → castigo 7%
Etapa 1 → castigo 12%

Ejemplo:

productividad = (cantidad * peso_ref) * (1 - castigo)

Conversión final a toneladas:

kg / 1000


## Flujo esperado en la app

1. Usuario toma foto
2. App llama /analizar_imagen
3. Muestra conteo sugerido
4. Usuario ajusta valores
5. App llama /calcular
6. Muestra productividad