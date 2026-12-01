import pytest

from app import create_app


# Aplicación Flask creada una sola vez para todos los tests
@pytest.fixture(scope="session")
def app():
    return create_app()

# Cliente de pruebas: peticiones a la API sin arrancar el servidor
@pytest.fixture
def client(app):
    return app.test_client()

# Grafo del metro ya construido por la aplicación
@pytest.fixture(scope="session")
def metro(app):
    return app.config["METRO"]