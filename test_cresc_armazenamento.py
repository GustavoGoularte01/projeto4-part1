from cresc_armazenamento import prever_armazenamento

def test_armazenamento_seguro():
    resultado = prever_armazenamento (inicial=100, taxa=10, ano=2)
    assert resultado[1] == 'Seguro'

def test_armazenamento_monirar():
    resultado = prever_armazenamento(inicial=600, taxa=20, ano=2)
    assert resultado [1] == 'Monitorar'

def test_retorno_valor_final():
    resultado = prever_armazenamento (inicial=1500, taxa=20, ano=3)
    assert resultado [1] == 'Upgrade necessário'

