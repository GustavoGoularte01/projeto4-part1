from temperatura_servidor import avaliar_temperatura

def test_temperatura_frio():
    assert avaliar_temperatura(10) == 'Frio'

def test_temperatura_ideal():
    assert avaliar_temperatura(23) == 'Ideal'

def test_temperatura_quente():
    assert avaliar_temperatura(41) == 'Alerta'

def test_temperatura_critica():
    assert avaliar_temperatura(75) == 'Risco Crítico'
