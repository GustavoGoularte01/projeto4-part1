def analisar_trafego(r1, r2, r3):
    media = (r1 + r2 + r3) / 3

    if media < 100:
        status = "Tráfego baixo"

    elif media < 500:
        status = "Tráfego moderado"

    else:
        status = "Tráfego alto"

    return media, status