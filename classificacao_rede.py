def classificar_latencia(lat:float):
    if lat < 10:
        return "Excelente"

    elif lat < 40:
        return "Boa"

    elif lat < 100:
        return "Regular"

    return "Ruim"
