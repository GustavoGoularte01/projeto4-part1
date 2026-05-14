def avaliar_cpu(uso: float):
    if uso < 40:
        return "Normal"

    elif uso <= 80:
        return "Alta"

    return "Sobrecarga"