from validar_certificado_digital import validar_certificado
from datetime import datetime,timedelta 

def test_validar_expirado():
    data_antiga = (datetime.now()- timedelta(days = 800)).strftime('%d/%m/%Y')
    assert (validar_certificado(data_antiga,1) == 'Expirado')

def test_validar_expira_breve():
    data_proxima= (datetime.now()- timedelta(days = 335)).strftime('%d/%m/%Y')
    assert (validar_certificado(data_proxima,1) == 'Certificado expira breve')

def test_validar_valido():
    data_recente = (datetime.now()- timedelta(days = 100)).strftime('%d/%m/%Y')
    assert (validar_certificado(data_recente,2) == 'Válido')


    