from memoria_servidor import avaliar_memoria

def test_memoria_instavel():
    assert avaliar_memoria(25.6) == 'Confortável'

def test_memoria_monitorar():
    assert avaliar_memoria(62.5) == 'Monitorar'

def test_memoria_critico():
    assert avaliar_memoria(92.3) == 'Crítico'
