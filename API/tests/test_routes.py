import pytest

ROUTE_URL = "/api/route"


def error_check(response, status):
    assert response.status_code == status
    assert response.is_json
    assert "error" in response.get_json()


# Comprueba que el endpoint de health funciona
def test_health_ok(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


# Comprueba una petición de ruta correcta
def test_ruta_valida(client):
    response = client.post(
        ROUTE_URL,
        json={"origin": "del-golfo", "destination": "santa-lucia"}
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["stations"] == [
        "del-golfo",
        "felix-u-gomez",
        "colonia-obrera",
        "santa-lucia"
    ]
    assert data["distance_km"] == pytest.approx(2.379, abs=1e-3)
    assert data["transfers"] == 1


# Se normalizan los nombres de las estaciones
def test_entrada_normalizada(client):
    response = client.post(
        ROUTE_URL,
        json={"origin": "  Talleres ", "destination": "REGINA"}
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["stations"][0] == "talleres"
    assert data["stations"][-1] == "regina"


# Comprueba que el cuerpo de la petición tenga un formato válido
@pytest.mark.parametrize(
    "kwargs",
    [
        pytest.param(
            {"data": '{"origin":', "content_type": "application/json"},
            id="json-mal-formado"
        ),
        pytest.param({"json": [1, 2]}, id="json-lista"),
        pytest.param({"json": "hola"}, id="json-texto"),
        pytest.param({"json": 42}, id="json-numero"),
    ],
)
def test_invalid_body(client, kwargs):
    response = client.post(ROUTE_URL, **kwargs)
    error_check(response, 400)

# Comprueba que se rechaza una petición que no indica que envía JSON
@pytest.mark.parametrize(
    "kwargs",
    [
        pytest.param({}, id="sin-cuerpo"),
        pytest.param(
            {"data": "origin=talleres", "content_type": "text/plain"},
            id="no-es-json"
        ),
    ],
)
def test_no_json(client, kwargs):
    response = client.post(ROUTE_URL, **kwargs)
    error_check(response, 415)

# Comprueba que los parámetros sean correctos
@pytest.mark.parametrize(
    "body",
    [
        pytest.param({}, id="sin-parametros"),
        pytest.param({"origin": "talleres"}, id="sin-destino"),
        pytest.param({"destination": "regina"}, id="sin-origen"),
        pytest.param(
            {"origin": "", "destination": "regina"},
            id="origen-vacio"
        ),
        pytest.param(
            {"origin": "   ", "destination": "regina"},
            id="origen-solo-espacios"
        ),
        pytest.param(
            {"origin": None, "destination": "regina"},
            id="origen-null"
        ),
        pytest.param(
            {"origin": 5, "destination": "regina"},
            id="origen-numero"
        ),
        pytest.param(
            {"origin": ["talleres"], "destination": "regina"},
            id="origen-lista"
        ),
        pytest.param(
            {"origin": {"id": "talleres"}, "destination": "regina"},
            id="origen-objeto"
        ),
    ],
)

def test_invalid_parameters(client, body):
    response = client.post(ROUTE_URL, json=body)
    error_check(response, 400)


def test_equal_orig_dest(client):
    response = client.post(
        ROUTE_URL,
        json={"origin": "talleres", "destination": "talleres"}
    )

    error_check(response, 400)


# Comprueba qué ocurre cuando alguna estación no existe
@pytest.mark.parametrize(
    "body",
    [
        pytest.param(
            {"origin": "talleres", "destination": "marte"},
            id="destino-desconocido"
        ),
        pytest.param(
            {"origin": "marte", "destination": "regina"},
            id="origen-desconocido"
        ),
        pytest.param(
            {"origin": "marte", "destination": "pluton"},
            id="ambos-desconocidos"
        ),
        pytest.param(
            {"origin": "x" * 10_000, "destination": "regina"},
            id="id-muy-largo"
        ),
    ],
)
def test_unknown_station(client, body):
    response = client.post(ROUTE_URL, json=body)
    error_check(response, 400)


# Simulacion de ruta inexistente entre las estaciones
def test_no_route(client, monkeypatch):
    monkeypatch.setattr(
        "app.routes.routes.find_route",
        lambda *args: None
    )

    response = client.post(
        ROUTE_URL,
        json={"origin": "talleres", "destination": "regina"}
    )

    error_check(response, 404)


# Comprueba los errores de Flask
def test_forbidden_method(client):
    response = client.get(ROUTE_URL)
    error_check(response, 405)


def test_endpoint_null(client):
    response = client.get("/api/no-existe")
    error_check(response, 404)

# Comprueba que la penalización por transbordo se aplica desde la API
def test_transfer_penalty(client):
    body = {"origin": "parque-fundidora", "destination": "padre-mier"}

    sin = client.post(ROUTE_URL, json=body).get_json()
    con = client.post(ROUTE_URL, json={**body, "transfer_penalty": 5}).get_json()

    assert sin["transfers"] == 2
    assert con["transfers"] == 1
    # distance_km es la distancia real: no incluye la penalización
    assert con["distance_km"] < con["cost"]


# Comprueba que se rechazan penalizaciones no válidas
@pytest.mark.parametrize(
    "penalty",
    [
        pytest.param("5", id="texto"),
        pytest.param(None, id="null"),
        pytest.param(True, id="booleano"),
        pytest.param(-1, id="negativa"),
        pytest.param(31, id="mayor-que-el-maximo"),
    ],
)
def test_invalid_transfer_penalty(client, penalty):
    response = client.post(
        ROUTE_URL,
        json={"origin": "talleres", "destination": "regina", "transfer_penalty": penalty}
    )
    error_check(response, 400)