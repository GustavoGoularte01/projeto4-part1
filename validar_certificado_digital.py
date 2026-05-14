from datetime import datetime,timedelta 

def validar_certificado(data_emissao:str,anos:int):
    data_emissao_obj = datetime.strptime(
        data_emissao,
        "%d/%m/%Y"
    )

    data_validade = data_emissao_obj.replace(
        year=data_emissao_obj.year + anos
    )

    hoje = datetime.now()

    dias_restantes = (
        data_validade - hoje
    ).days

    if dias_restantes < 0:
        return "Expirado"

    elif dias_restantes <= 30:
        return "Certificado expira breve"

    return "Válido"