from identificador_evento import gerar_id_evento
import os

def test_hash_retorna_string():

    resultado = gerar_id_evento(
        "server01",
        "2026-05-13 10:00:00"
    )

    assert isinstance(resultado, str)


def test_hash_sha256_tamanho():

    resultado = gerar_id_evento(
        "server01",
        "2026-05-13 10:00:00"
    )

    assert len(resultado) == 64


def test_hash_diferente_para_eventos_diferentes():

    hash1 = gerar_id_evento(
        "server01",
        "2026-05-13 10:00:00"
    )

    hash2 = gerar_id_evento(
        "server02",
        "2026-05-13 10:00:00"
    )

    assert hash1 != hash2


def test_hash_igual_para_mesmos_dados():

    hash1 = gerar_id_evento(
        "server01",
        "2026-05-13 10:00:00"
    )

    hash2 = gerar_id_evento(
        "server01",
        "2026-05-13 10:00:00"
    )

    assert hash1 == hash2
