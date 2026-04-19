from ultralytics import YOLO

# 🔥 cargar una sola vez
model = YOLO("model_yolo/weights/best.pt")

def predict(img):
    return model.predict(img, conf=0.25)

def get_model():
    return model