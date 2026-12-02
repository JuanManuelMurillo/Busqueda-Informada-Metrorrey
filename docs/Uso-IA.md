# Utilización de herramientas de inteligencia artificial

---

## Registros

### IA-01 - Reglas del `.gitignore`

| Campo              | Valor                                  |
|--------------------|----------------------------------------|
| Fecha              | 2026-11-10                             |
| Autor              | Juan Manuel Murillo López              |
| Herramienta        | Claude Code                            |
| Ficheros afectados | `.gitignore`                           |
| Decisión           | Aceptado                               |

#### Motivo

El repositorio se creó con la plantilla de `.gitignore` de Node de GitHub, que no cubría los ficheros generados por un proyecto con frontend en React y backend en Python. Se usó la IA para completar las reglas faltantes.

#### Prompts

1. 
   This .gitignore was created using the Node gitignore in Github, it's missing the configuration to ignore Python and React generated files. Add the rules to dismiss this files, including the Python .venv configuration.

#### Salida obtenida

La IA revisó el `.gitignore` existente para no duplicar reglas ya presentes (`node_modules/`, `dist`, `.env*`, `coverage`, `.cache`, `.vite/`) y añadió al final tres bloques:

- **React:** `build/`, `*.local`, `storybook-static/`, `playwright-report/`, `test-results/`.
- **Python:** bytecode (`__pycache__/`, `*.py[cod]`), empaquetado (`*.egg-info/`, `wheels/`, …), informes de tests y cobertura (`.pytest_cache/`, `htmlcov/`, `.coverage`), Jupyter (`.ipynb_checkpoints`), entornos virtuales (`.venv/`, `venv/`, `env/`, `ENV/`, `.python-version`) y cachés de linters (`.mypy_cache/`, `.ruff_cache/`, …).
- **SO / editores:** `.DS_Store`, `Thumbs.db`, `.idea/`, `.vscode/*` (excepto `settings.json` y `extensions.json`), `*.swp`.

#### Qué se aceptó y qué se descartó

- **Aceptado:** todas las reglas propuestas, sin modificaciones.


#### Revisión y validación

- Se revisaron las reglas una a una comparándolas con las plantillas oficiales de GitHub para Node y Python.
- Se comprobó con `git status --ignored` que el entorno virtual (`API/.venv/`), las carpetas `__pycache__/` y los ficheros `.env` quedan ignorados, y que los `.env.example` sí se incluyen en el repositorio.

---

### IA-02 - Instrucciones de ejecución y formato del README

| Campo              | Valor                                  |
|--------------------|----------------------------------------|
| Fecha              | 2026-11-10                             |
| Autor              | Juan Manuel Murillo López              |
| Herramienta        | Claude Code                            |
| Ficheros afectados | `README.md`                            |
| Decisión           | Modificado                             |

#### Motivo

Se utilizó la IA para incorporar las instrucciones necesarias para ejecutar el proyecto en Windows, corroborar la consistencia de las instrucciones de ejecución existentes y mejorar la presentación y organización del contenido mediante ajustes de formato Markdown.

#### Prompts

Las instrucciones se generaron y actualizaron de forma incremental, a medida que cambiaba la configuración del proyecto:

1. 
   Add the instructions to run the whole project (client and API) on Windows.
2. 
   Review and verify the existing instructions to ensure they're correct and consistent with the project configuration.
3. 
   Improve the Markdown styling of the README to make it more organized and readable.


#### Salida obtenida

| Prompt | Cambio en el README |
|--------|---------------------|
| 1 | Sección **API (Flask)**: estructura de carpetas, requisitos, instalación (entorno virtual y `pip install`), ejecución (`python run.py`) y comprobación con `curl` del endpoint `/api/health` en Windows. Sección **Cliente (React)**: instalación, ejecución (`npm start`), tabla de variables de `client/.env` y ejemplo de uso de `API_URL` en Windows. |
| 2 | Revisión de secciones **Estructura del proyecto** y **Ejecución del proyecto** al inicio del README: requisitos (Python 3.10+, Node.js 18+), instalación conjunta, ejecución en dos terminales y comprobación. |
| 3 | Estilización de secciones de documentación en el README del proyecto. |

#### Qué se aceptó y qué se descartó

- **Aceptado:** las instrucciones de instalación y ejecución de la API y del cliente y las mejoras del formato Markdown.

#### Revisión y validación

- Se siguieron las instrucciones del README desde cero: creación del entorno virtual, instalación de dependencias, copia de los `.env` y arranque de la API y del cliente en dos terminales.

---

### IA-03 - Tokens de diseño del frontend

| Campo              | Valor                                  |
|--------------------|----------------------------------------|
| Fecha              | 2026-11-20                             |
| Autor              | Juan Manuel Murillo López              |
| Herramienta        | Claude Code                            |
| Ficheros afectados | `client/src/token.css`                 |
| Decisión           | Aceptado                               |

#### Motivo

Se usó la IA para definir los tokens de diseño (variables CSS) del frontend a partir de la identidad visual de Metrorrey, de modo que todos los componentes compartan la misma paleta de colores.

#### Prompts

1. 
   Using the colour palette of the image MapaMetroMonterrey.png, generate a set of tokens for a web application frontend using the material design 3 guidelines.

#### Salida obtenida

Fichero `client/src/token.css` con variables CSS en `:root`:

- **Colores base** del plano y del logotipo de Metrorrey: fondo del mapa (`#ECE7DD`), azul marino del aro del logotipo (`#013A73`), rojo de la "m" (`#E40A20`) y blanco.
- **Escalas de cada color** generadas a partir de los colores base.
- **Colores de las líneas** del plano: L1 `#F9B036`, L2 `#68B75D` y L3 `#E9511C`.
- **Tokens semánticos** que usan los componentes (`--color-bg`, `--color-surface`, `--color-text`, `--color-heading`, `--color-primary`, `--color-accent`, …), definidos a partir de las escalas.

#### Qué se aceptó y qué se descartó

- **Aceptado:** los tokens generados.

#### Revisión y validación

- Se utilizaron los tokens en el desarrollo de la aplicación.

---

### IA-04 - Coordenadas de las estaciones para el mapa del frontend

| Campo              | Valor                                  |
|--------------------|----------------------------------------|
| Fecha              | 2026-11-20                             |
| Autor              | Juan Manuel Murillo López              |
| Herramienta        | Claude Code                            |
| Ficheros afectados | `client/src/shared/data/stations.js`   |
| Decisión           | Aceptado                               |

#### Motivo

El mapa de la interfaz dibuja cada estación en una posición `(x, y)`. Se usó la IA para extraer posiciones aproximadas de las estaciones a partir de la imagen del plano del Metrorrey que acompaña al enunciado (`docs/MapaMetroMonterrey.png`), de forma que el mapa de la aplicación reproduzca la forma del plano oficial.

#### Prompts

1. 
   Using the image MapaMetroMonterrey.png, add to stations.js the aproximated coordinates (x, y) to each station.

#### Salida obtenida

Lista de las 38 estaciones actualizadas en `client/src/shared/data/stations.js`, cada una con sus coordenadas `x`/`y` en píxeles del plano.

Estas coordenadas solo se usan para dibujar el mapa de la interfaz. El algoritmo A* usa las coordenadas geográficas reales de `API/app/data/metro.json`.

#### Qué se aceptó y qué se descartó

- **Aceptado:** coordenadas de las estaciones.

#### Revisión y validación

- Se comparó el gráfico generado con el mapa de la imagen y se corroboró su correctitud.

---

### IA-05 - Tamaños de imagen para el favicon

| Campo              | Valor                                                                   |
|--------------------|-------------------------------------------------------------------------|
| Fecha              | 2026-11-20                                                              |
| Autor              | Juan Manuel Murillo López                                               |
| Herramienta        | Claude Code                                                             |
| Ficheros afectados | `client/public/favicon.ico`, `client/public/logo192.png`, `client/public/logo512.png` |
| Decisión           | Aceptado                                                                |

#### Motivo

Se usó la IA para sustituir el icono por defecto de Create React App por el logotipo de Metrorrey y generar los distintos tamaños de imagen que necesita la aplicación (pestaña del navegador e iconos de instalación).

#### Prompts

1. 
   Add the Metrorrey icon to the favicon of the app

#### Salida obtenida

- Al no existir el logotipo como archivo en el proyecto, la IA lo recortó de la esquina superior derecha del plano `docs/MapaMetroMonterrey.png` y aplicó una máscara circular para que el fondo alrededor del logotipo quedara transparente.
- A partir de esa imagen generó con ImageMagick:
  - `favicon.ico` con los tamaños 16, 32, 48 y 64 px (icono de la pestaña del navegador).
  - `logo192.png` (192 × 192 px) y `logo512.png` (512 × 512 px), usados por `index.html` y `manifest.json` como iconos de la aplicación.

#### Qué se aceptó y qué se descartó

- **Aceptado:** el recorte del logotipo y los tres ficheros de icono, sin modificaciones.

#### Revisión y validación

- Se comprobó la visualización correcta del icono en la pestaña del navegador

---

### IA-06 - Revisión de fallos en la carpeta `routes` de la API

| Campo              | Valor                                                                                   |
|--------------------|-----------------------------------------------------------------------------------------|
| Fecha              | 2026-11-27                                                                              |
| Autor              | Jesús David De Amorim Arciniegas                                                        |
| Herramienta        | Claude Code                                                         		               |
| Ficheros afectados | `API/app/routes/routes.py`, `API/app/routes/health.py`, `API/app/routes/__init__.py`    |
| Decisión           | Aceptado 				                                                                     |

#### Motivo

Antes de la entrega se quería comprobar si los endpoints de la API respondían adecuadamente a entradas no previstas. Se usó la IA como revisor externo para localizar y listar los casos sin tratar en los ficheros de la carpeta `routes.

#### Prompts

1. 
   Localiza fallos no contemplados y no solucionados en el repositorio de routes (routes.py, health.py e __init__.py)

#### Salida obtenida

La IA leyó los tres ficheros y lanzó peticiones de prueba contra la API con el cliente de pruebas de Flask. Informó de estos fallos:

**`routes.py`**

| # | Fallo | Prueba que lo muestra |
|---|-------|-----------------------|
| 1 | Un id desconocido llega al algoritmo y provoca un `KeyError` y un 500 en HTML | `"destination": "marte"`, `"origin": "Talleres"` |
| 2 | Si la petición es una lista o un texto, se genera un error con el `data.get()` | Cuerpo `[1]` o `"hola"`: `AttributeError`, 500 |
| 3 | Un mismo mensaje ("Faltan los parámetros") para JSON mal formado, falta de cabecera, tipo incorrecto o parámetro ausente.| Varias peticiones distintas dan el mismo 400 |
| 4 | No se limpia la entrada: un texto de solo espacios pasa la validación | `"origin": "   "`: 500 |
| 5 | Origen igual a destino no se rechaza y devuelve un 200 con distancia 0 | `talleres → talleres` |
| 6 | El resultado de `find_route` se devuelve sin comprobar si es `None` (sin camino) |
| 7 | La ruta no acepta la barra final | `POST /api/route/`: 404 en HTML |
| 8 | El comentario de la línea 18 dice que el grafo "se construye" ahí, pero en ese punto solo se lee de `current_app.config` |

**`health.py`**

| # | Fallo |
|---|-------|-----------------------|
| 9 | Devuelve `{"status": "ok"}` sin comprobar que el grafo del metro esté cargado, así que no garantiza que la API pueda calcular rutas |

**`__init__.py`**

| # | Fallo | Prueba que lo muestra |
|---|-------|-----------------------|
| 10 | `register_blueprints` solo registra los blueprints y no añade manejadores de error, así que los 404, 405 y 500 salen en HTML aunque el cliente espera JSON | `GET /api/route`: 405 en HTML |
| 11 | El prefijo `/api` se repite en cada registro, en lugar de definirse una sola vez |

La IA propuso además añadir en `register_blueprints` un manejador de errores que devuelva JSON.

#### Qué se aceptó y qué se descartó

- **Aceptado:** todas las señalizaciones a pesar de ser solventadas a nivel de frontend, se decidió solventar estos fallos para garantizar respuestas coherentes por parte del servidor y se solventaron añadiendo mas comprobaciones para abarcar los posibles fallos, acompañados con sus respectivos mensajes de error

#### Revisión y validación

- Se reprodujeron manualmente los casos de peticiones de las tabla de "Prueba que lo muestra" y se confirmaron los errores indicados.
- Se repitieron las mismas peticiones y todas devuelven JSON con el código esperado (400/404) en lugar de 500
- Se comprobó nuevamente que el cliente sigue calculando rutas válidas tras los cambios integrados

---

### IA-07 - Propiedad matemática para comprobar la consistencia de la heurística

| Campo              | Valor                                  |
|--------------------|----------------------------------------|
| Fecha              | 2026-11-28                             |
| Autor              | Jesús David De Amorim Arciniegas       |
| Herramienta        | Gemini                                 |
| Ficheros afectados | `API/tests/test_algorithm.py`          |
| Decisión           | Aceptado                               |

#### Motivo

Al escribir los tests del algoritmo se quería comprobar, además de que la heuristica no sobreestima el coste real (admisibilidad), que la estimación varía de forma coherente al pasar de un nodo a sus vecinos. Se usó la IA para identificar qué propiedad matemática permite expresar y medir esa condición.

#### Prompts

1. 
   Propiedad matemática que me permita medir la coherencia en la variación de una estimación de distancia

#### Salida obtenida

La IA propuso cinco propiedades:

1. Continuidad de Lipschitz
2. Razón de Variación Total
3. Desigualdad triangular
4. Suavidad de segundo orden
5. Varianza de Allan

#### Qué se aceptó y qué se descartó

- **Aceptado: desigualdad triangular.** Aplicada a la heurística, es exactamente la condición de consistencia de A*: para cada arista (n, n') se cumple h(n) ≤ c(n, n') + h(n'). Es decir, la estimación desde n no puede superar el coste de dar un paso hasta n' más la estimación desde n'. Se eligió porque:
  - Se puede comprobar de forma local, arista por arista, con los datos del grafo.
  - Tiene consecuencias directas sobre A*: junto con h(destino) = 0 implica que la heurística es admisible, y garantiza que cuando un nodo se expande ya tiene su coste mínimo, por lo que la lista cerrada no tiene que reabrirse.
- **Descartado: Resto de opciones.** Al analizar las posibilidades, por las razones antes mencionadas se decidió optar por la desigualdad triangular.

#### Revisión y validación

- Se contrastó la propiedad con la definición de heurística consistente.
- Se implementó en `test_heuristic_consistent`, que la comprueba en todas las aristas del grafo para cada estación destino posible, con un margen de 1e-6 por redondeo.

---

### IA-08 - Instrucciones de ejecución de los tests y dependencia de pytest

| Campo              | Valor                                  |
|--------------------|----------------------------------------|
| Fecha              | 2026-11-30                             |
| Autor              | Jesús David De Amorim Arciniegas       |
| Herramienta        | Claude                                 |
| Ficheros afectados | `README.md`, `API/requirements.txt`    |
| Decisión           | Aceptado                               |

#### Motivo

Tras añadir los tests en `API/tests/`, era necesario incluir pytest entre las dependencias del proyecto y documentar en el README cómo ejecutarlos, para así comprobar el algoritmo y la API. Se usó la IA para saber cómo declarar la dependencia y cómo explicarlo para posteriormente integrarlo en el README.

#### Prompts

1. 
   Indica las instrucciones necesarias para poder ejecutar los tests del proyecto y agregarlo en el README.md

#### Salida obtenida

| Cambio | Contenido |
|--------|-----------|
| `requirements.txt` | Recomendación de añadir `pytest>=8,<10`, e instrucciones para instalarlo en un entorno virtual ya creado con `pip install -r requirements.txt`. |
| `README.md` | Sección **Tests**: ubicación de los tests, tabla con lo que comprueba cada archivo (`test_algorithm.py`, `test_routes.py` y `conftest.py`), comandos de ejecución para macOS / Linux y Windows, resultado esperado (`31 passed`). |

#### Qué se aceptó y qué se descartó

- **Aceptado:** la línea de `requirements.txt` y la sección del README, sin modificaciones.

#### Revisión y validación

- Se instaló pytest con `pip install -r requirements.txt` en el entorno virtual existente y se comprobó que solo se añadía la nueva dependencia.
- Se siguieron los comandos de la sección del README desde la carpeta `API`, con el resultado `31 passed`.
- Se comprobó que la tabla de la sección coincide con los tests realmente incluidos en `API/tests/`.

---

### IA-09 - Estilo del componente deslizable de transbordos

| Campo              | Valor                                  |
|--------------------|----------------------------------------|
| Fecha              | 2026-12-02                             |
| Autor              | Juan Manuel Murillo López              |
| Herramienta        | Claude Code                            |
| Ficheros afectados | `TransferPenaltyInput.css`             |
| Decisión           | Modificado                             |

#### Motivo

Se utilizó la IA para añadir reglas de estilos al componente TransferPenaltyInput y mejorarlo estéticamente.

#### Prompts


1. 
   Generate a css for the slidable input in TransferPenaltyInput.jsx, use the global application tokens.
   The input should look as a progress bar, filling with the user input.
   Add labels at the bottom, with a thin line connecting with the progress bar.
   The input must have labels from 0 to 30, each 5 steps.


#### Salida obtenida

Nuevas reglas de estilo en `TransferPenaltyInput.css`.


#### Qué se aceptó y qué se descartó

- **Aceptado:** las reglas de css.

#### Revisión y validación

- Se revisó manualmente la estética y funcionamiento del componente con las nuevas reglas de estilo, que cumple con la estética y responsividad esperada.

---