from espaco_servidor import avaliar_disco

def test_disco_seguro():
    assert avaliar_disco(40) == 'Seguro'

def test_disco_atencao():
    assert avaliar_disco(39) == 'Atenção'

def test_disco_critico():
    assert avaliar_disco(19) == 'Crítico'