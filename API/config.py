# Librería estándar para interactuar con el sistema operativo.
# Aquí se usa os.getenv() para leer las variables de entorno (PORT, HOST, FLASK_DEBUG)
import os
# Librería estándar para manejar rutas de archivos y carpetas (unicidad de funcionamiento entre distintos SO)               
from pathlib import Path
# Carga el archivo .env como variables de entorno
from dotenv import load_dotenv

# Se obtiene la ruta de API para luego obtener ".env"
# Si no existe API/.env se usan los valores de Config por defecto
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"    # Modo debug desactivado por defecto
    HOST = os.getenv("HOST", "0.0.0.0")             # Se aceptan conexiones de cualquier sitio
    PORT = int(os.getenv("PORT", "8080"))           # Puerto de la API
