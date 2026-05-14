def avaliar_disco(espaco_livre:float):
    if espaco_livre >= 40:
        return "Seguro"

    elif espaco_livre >= 20:
        return "Atenção"

    return "Crítico"