# Busqueda-Informada-Metrorrey

Práctica curso 2026-27: Metro de Monterrey (Metrorrey). Inteligencia Artificial GII (+ ADE).

## Autores

**Grupo de trabajo nº:** 220 · **Grupo de clase:** 5S2M

| Nombre                             | Rol          |
|------------------------------------|--------------|
| _Cisneros Sánchez Adrián_          | Miembro      |
| _De Amorim Arciniegas Jesús David_ | Miembro      |
| _Macías Vicente León_              | Miembro      |
| _Murillo López Juan Manuel_        | Miembro      |
| _Sánchez Martín Daniel_            | Miembro      |
| _Zhu Zhang Zhende_                 | Coordinador  |

## Resumen de la práctica

Aplicación web que calcula y muestra el **trayecto óptimo entre dos estaciones** del metro de Monterrey (Metrorrey) usando el **algoritmo de búsqueda A***.

| Línea | Color    | Recorrido                                          |
|-------|----------|----------------------------------------------------|
| 1     | Amarillo | Talleres → Exposición                              |
| 2     | Verde    | Sendero → General Ignacio Zaragoza                 |
| 3     | Rojo     | General Ignacio Zaragoza → Hospital Metropolitano  |

Transbordos: **Cuauhtémoc** (L1 ↔ L2), **General Ignacio Zaragoza** (L2 ↔ L3) y **Félix U. Gómez** (L1 ↔ L3).
Por defecto se busca la ruta de **menor distancia**. Opcionalmente se puede indicar una **penalización por transbordo** en minutos (de 0 a 30), que se convierte en kilómetros equivalentes con la velocidad media del metro (30 km/h) y hace que A* prefiera rutas con menos cambios de línea. La distancia que se muestra es siempre la real.

El enunciado completo está en [docs/Enunciado.pdf](docs/Enunciado.pdf) y las fuentes de los datos en [docs/Referencias-datos.txt](docs/Referencias-datos.txt).

## Estructura

```
API/                          Backend en Python (Flask) → http://localhost:8080
├── app/
│   ├── data/metro.json       Estaciones, líneas, transbordos y longitud de cada tramo
│   ├── models/metro.py       Grafo del metro (lista de adyacencia)
│   ├── search/
│   │   ├── a_star.py         Algoritmo A*
│   │   ├── cost.py           g(n): km recorridos por la vía
│   │   └── heuristic.py      h(n): km en línea recta hasta el destino
│   ├── services/             Lógica del cálculo de rutas
│   └── routes/               Endpoints de la API
└── run.py                    Punto de entrada

client/                       Frontend en React → http://localhost:3000
└── src/
    ├── views/                Pantalla principal
    ├── viewmodels/           Estado y acciones de la vista
    ├── services/             Llamadas a la API
    ├── models/               Modelo de la ruta
    └── shared/               Componentes (mapa, selectores, ruta) y datos de dibujo
```

## Requisitos

- **Python 3.10** o superior
- **Node.js 18** o superior (incluye `npm`)

## Instalación (solo la primera vez)

Desde la carpeta raíz del proyecto.

**macOS / Linux** (Terminal):

```bash
cd API
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cd ../client
npm install
cd ..
```

**Windows** (PowerShell o CMD; si `py` no existe, usa `python`):

```bat
cd API
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
cd ..\client
npm install
cd ..
```

## Ejecución

Hacen falta **dos terminales** abiertas en la carpeta raíz del proyecto: una para la API y otra para el cliente.

**macOS / Linux**

Terminal 1 (API):

```bash
cd API
.venv/bin/python run.py
```

Terminal 2 (cliente):

```bash
cd client
npm start
```

**Windows**

Terminal 1 (API):

```bat
cd API
.venv\Scripts\python run.py
```

Terminal 2 (cliente):

```bat
cd client
npm start
```

El navegador se abre en **http://localhost:3000**. Para detener cada parte, pulsa `Ctrl+C` en su terminal.

## Comprobar que funciona

- Abre http://localhost:3000, elige una estación de origen y otra de destino y pulsa **Calcular ruta**.
- La API también se puede probar directamente: http://localhost:8080/api/health debe responder `{"status":"ok"}`.

## Tests

Los tests están en `API/tests/` y se ejecutan con **pytest**, que se instala junto con el resto de dependencias (`requirements.txt`). No hace falta arrancar la API: los tests usan el cliente de pruebas de Flask.

| Archivo                   | Qué comprueba |
|---------------------------|---------------|
| `tests/test_algorithm.py` | A* obtiene el mismo coste que una búsqueda de Dijkstra en los 1406 pares origen–destino, sin penalización y con penalizaciones de 1, 3, 10 y 30 minutos; cada ruta es válida tramo a tramo; la penalización hace preferir rutas con menos transbordos; y la heurística h(n) es admisible y consistente. |
| `tests/test_routes.py`    | El endpoint `/api/health`, rutas válidas, la penalización por transbordo y todos los errores de `/api/route`: cuerpo no JSON (415), parámetros inválidos, penalización no válida, estaciones no registradas u origen igual a destino (400), ruta inexistente (404), método no permitido (405) y endpoint inexistente (404). |
| `tests/conftest.py`       | Fixtures compartidas: la aplicación, el cliente de pruebas y el grafo del metro. |

Desde la carpeta raíz del proyecto:

**macOS / Linux**

```bash
cd API
.venv/bin/python -m pytest -v
```

**Windows**

```bat
cd API
.venv\Scripts\python -m pytest -v
```

La ejecución termina con `42 passed`. La opción `-v` muestra el resultado de cada test por separado; sin ella se muestra solo el resumen.

## API

| Método | Ruta          | Body                                               | Respuesta                                         |
|--------|---------------|----------------------------------------------------|---------------------------------------------------|
| GET    | `/api/health` | —                                                  | `{"status": "ok"}`                                |
| POST   | `/api/route`  | `{"origin": "talleres", "destination": "regina"}`  | `{"stations": ["talleres", …, "regina"], "distance_km": 13.91}` |

Los identificadores de estación son los de [API/app/data/metro.json](API/app/data/metro.json).

Si la petición no es válida, la API responde en JSON con un campo `error`:

| Código | Cuándo se produce |
|--------|-------------------|
| 400    | El cuerpo no es un objeto JSON; faltan `origin` o `destination`, no son texto o están vacíos; origen y destino son la misma estación; alguna estación no existe; `transfer_penalty` no es un número o está fuera de 0–30 |
| 404    | No existe ruta entre las estaciones, o el endpoint no existe |
| 405    | Método no permitido (por ejemplo, GET en `/api/route`) |
| 415    | La petición no indica que envía JSON (cabecera `Content-Type`) |
| 503    | El grafo del metro no está cargado (`/api/health`) |

## Configuración (opcional)

Por defecto la API usa el puerto **8080** y el cliente el **3000**. Para cambiarlos, copia los archivos de ejemplo y edítalos:

- `API/.env.example` → `API/.env` (`PORT` de la API)
- `client/.env.example` → `client/.env` (`PORT` del cliente y `REACT_APP_API_PORT`, que debe coincidir con el de la API)

Después de cambiarlos, reinicia las dos partes.
