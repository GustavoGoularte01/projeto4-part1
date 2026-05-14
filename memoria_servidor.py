def avaliar_memoria(mem:float):
    if mem < 50:
        return "Confortável"

    elif mem < 85:
        return "Monitorar"

    return "Crítico"