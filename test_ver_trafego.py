from ver_trafego import analisar_trafego

def test_trafego_inicial():
    resultado = analisar_trafego(50, 60, 70)
    assert resultado[1] == 'Tráfego baixo'

def test_trafego_moderado():
    resultado = analisar_trafego(200, 300, 400)
    assert resultado[1] == 'Tráfego moderado'

def test_trafego_alto():
    resultado = analisar_trafego(600, 700, 800)
    assert resultado[1] == 'Tráfego alto'
    