import hashlib

def gerar_id_evento(nome_servidor:str, timestamp:str):
    dados = nome_servidor + timestamp

    hash_evento = hashlib.sha256(
        dados.encode()
    ).hexdigest()

    return hash_evento
