from uso_cpu import avaliar_cpu

def test_porcentagem_normal():
    assert avaliar_cpu(20.5) == 'Normal'

def teste_porcentagem_alta():
    assert avaliar_cpu(56.2) == 'Alta'

def teste_porcentagem_critico():
    assert avaliar_cpu( 95.6) == 'Sobrecarga'
    