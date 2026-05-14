from diagnostico_geral import avaliar_datacenter

def test_servidor_critico_por_temperatura():

    resultado = avaliar_datacenter(
        temp=80,
        cpu=50,
        mem=40,
        lat=20,
        disco=50
    )

    assert resultado == "Servidor crítico"


def test_servidor_critico_por_cpu():

    resultado = avaliar_datacenter(
        temp=30,
        cpu=95,
        mem=40,
        lat=20,
        disco=50
    )

    assert resultado == "Servidor crítico"


def test_servidor_critico_por_memoria():

    resultado = avaliar_datacenter(
        temp=30,
        cpu=50,
        mem=95,
        lat=20,
        disco=50
    )

    assert resultado == "Servidor crítico"


def test_servidor_critico_por_disco():

    resultado = avaliar_datacenter(
        temp=30,
        cpu=50,
        mem=40,
        lat=20,
        disco=5
    )

    assert resultado == "Servidor crítico"


def test_servidor_em_alerta_por_latencia():

    resultado = avaliar_datacenter(
        temp=30,
        cpu=50,
        mem=40,
        lat=120,
        disco=50
    )

    assert resultado == "Servidor em alerta"


def test_servidor_em_alerta_por_temperatura():

    resultado = avaliar_datacenter(
        temp=50,
        cpu=50,
        mem=40,
        lat=20,
        disco=50
    )

    assert resultado == "Servidor em alerta"


def test_servidor_estavel():

    resultado = avaliar_datacenter(
        temp=30,
        cpu=50,
        mem=40,
        lat=20,
        disco=50
    )

    assert resultado == "Servidor estável"