def prever_armazenamento(inicial:float,taxa:float,ano:int):
    armazenamento_final = (
        inicial * (1 + taxa / 100) ** ano
    )

    if armazenamento_final < 500:
        status = "Seguro"

    elif armazenamento_final < 2000:
        status = "Monitorar"

    else:
        status = "Upgrade necessário"

    return armazenamento_final, status