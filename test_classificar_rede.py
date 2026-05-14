from classificacao_rede import classificar_latencia
 
def test_latencia_excelente():
    assert classificar_latencia(9) == 'Excelente'

def test_latencia_boa():
    assert classificar_latencia(39) =='Boa'

def test_latencia_regular():
    assert classificar_latencia(99) == 'Regular'

def test_latencia_ruim():
    assert classificar_latencia(100) == 'Ruim'
