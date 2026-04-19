def calc_etapa1(n, peso):
    return ((n * peso) * 0.88) / 1000

def calc_etapa2(n, peso):
    return ((n * peso) * 0.93) / 1000

def calc_etapa3(n, peso):
    return ((n * peso) * 0.97) / 1000


def calcular_productividad(conteo, peso_ref):
    prod1 = calc_etapa1(conteo["etapa_1"], peso_ref)
    prod2 = calc_etapa2(conteo["etapa_2"], peso_ref)
    prod3 = calc_etapa3(conteo["etapa_3"], peso_ref)

    return {
        "etapa_1": prod1,
        "etapa_2": prod2,
        "etapa_3": prod3,
        "total": prod1 + prod2 + prod3
    }