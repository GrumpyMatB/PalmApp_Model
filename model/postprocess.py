from collections import Counter

def contar_etapas(results, model):
    clases = results[0].boxes.cls.tolist()
    clases = [int(c) for c in clases]
    
    nombres = model.names
    etiquetas = [nombres[c] for c in clases]
    
    conteo = Counter(etiquetas)
    
    return {
        "etapa_1": conteo.get("Etapa 1", 0),
        "etapa_2": conteo.get("Etapa 2", 0),
        "etapa_3": conteo.get("Etapa 3", 0)
    }