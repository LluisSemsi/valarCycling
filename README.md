# ValarCycling

Aplicación web y móvil (PWA) para el seguimiento de mi ciclismo, alimentada con los datos de mi cuenta de Strava.

Es también un proyecto de aprendizaje de Python: la app se construye bloque a bloque, y cada bloque se prueba con datos reales antes de pasar al siguiente.

## Principio de diseño

La app sincroniza los datos de Strava en **su propia base de datos** y trabaja siempre desde ahí. Nunca consulta Strava en tiempo real para pintar pantallas, porque los límites de peticiones de la API son ajustados.

## Stack

| Capa | Tecnología |
|---|---|
| Backend | Python 3.13 + FastAPI (+ Pydantic, pydantic-settings) |
| Base de datos | PostgreSQL + SQLAlchemy 2.0 + Alembic |
| Sincronización | httpx + APScheduler y webhooks de Strava |
| Frontend | Jinja2 + HTMX, ECharts (gráficas), Leaflet (mapas) |
| Móvil | PWA instalable |
| Calidad | pytest, ruff |
| Dependencias | uv (`pyproject.toml` + `uv.lock`) |
| Contenedores | Docker + Docker Compose |
| Despliegue | AWS Lightsail + Caddy (HTTPS) + dominio de Cloudflare |

## Requisitos

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (motor WSL2 en Windows)
- [git](https://git-scm.com/)
- [uv](https://docs.astral.sh/uv/): solo para gestionar dependencias y para que el editor tenga autocompletado. La app se ejecuta siempre en el contenedor.

## Puesta en marcha (desarrollo)

```powershell
git clone https://github.com/TU_USUARIO/ValarCycling.git
cd ValarCycling
uv sync                      # .venv local, solo para el editor
docker compose up --build
```

- App: <http://127.0.0.1:8001>
- Documentación interactiva de la API: <http://127.0.0.1:8001/docs>

El código se monta en el contenedor con un *bind mount*: al guardar un fichero, la app se recarga sola.

## Comandos habituales

```powershell
docker compose up                       # arrancar
docker compose up --build               # arrancar reconstruyendo la imagen (tras cambiar dependencias)
docker compose down                     # parar y eliminar los contenedores
docker compose exec app ruff check      # linter
docker compose exec app ruff format     # formateo
uv add PAQUETE                          # nueva dependencia (luego: docker compose up --build)
uv add --dev PAQUETE                    # dependencia solo de desarrollo
```

## Estructura

```
ValarCycling/
├── app/
│   ├── __init__.py
│   └── main.py               # aplicación FastAPI
├── compose.yaml              # servicios comunes (base)
├── compose.override.yaml     # solo desarrollo: puertos, bind mount, recarga
├── Dockerfile
├── pyproject.toml
├── uv.lock
├── .python-version
├── .dockerignore
├── .gitattributes
└── .gitignore
```

## Configuración de Docker

- **Imagen**: `python:3.13-slim` con uv copiado de su imagen oficial.
- **Entorno virtual del contenedor en `/opt/venv`** (`UV_PROJECT_ENVIRONMENT`), fuera de `/app`, para que el bind mount no lo tape con el `.venv` de Windows.
- Las dependencias se instalan en una capa propia (`uv sync --locked`) antes de copiar el código, para aprovechar la caché de Docker.
- **Producción** (`compose.yaml`): `fastapi run`. **Desarrollo** (`compose.override.yaml`): `fastapi dev` con recarga, puerto `127.0.0.1:8001 → 8000` y `WATCHFILES_FORCE_POLLING=true`.
- El puerto 8001 se usa porque el 8000 lo ocupa otro proyecto en el mismo equipo.

## Notas para Windows

- **Saltos de línea**: `.gitattributes` fuerza LF (`* text=auto eol=lf`) para que los ficheros funcionen dentro de los contenedores Linux. Se recomienda también `git config --global core.autocrlf false`.
- **Recarga en caliente**: con el código en `C:\` los eventos de fichero no llegan al contenedor, por eso se usa *polling*.
- **Control de aplicaciones de Windows**: si bloquea el Python que gestiona uv (`~\.local\bin\python3.13.exe`), instala el Python oficial (`winget install -e --id Python.Python.3.13`) y define la variable de usuario `UV_PYTHON_PREFERENCE=only-system`.
- **Dos equipos**: `git pull` al empezar y `git push` al acabar. Tras un cambio de dependencias, ejecuta `uv sync` y `docker compose up --build`.

## Hoja de ruta

1. **Fase 1: Cimientos**: esqueleto del proyecto (FastAPI, PostgreSQL, login y despliegue con Docker), conexión con Strava, importación del histórico y actividades con mapa y gráficas.
2. **Fase 2: Rendimiento**: sincronización automática por webhooks, panel de evolución, potencia (FTP, W/kg, curva), carga y forma (CTL/ATL/TSB) y puertos favoritos.
3. **Fase 3: Gestión y planificación**: PWA y avisos, material y mantenimiento, objetivos, entrenamientos planificados, previsión del tiempo y resumen semanal con IA.
4. **Fase 4: Carreras e informes**: mis carreras, buscador de cicloturistas, estimación de tiempos, gastos e informes en PDF.

## Estado

- [x] Bloque 1 · Paso 0: entorno de Windows
- [x] Bloque 1 · Paso 1: proyecto uv y "hola mundo" de FastAPI
- [x] Bloque 1 · Paso 2: app dockerizada con Compose y recarga en caliente
- [ ] Bloque 1 · Paso 3: PostgreSQL en Compose
- [ ] Bloque 1 · Pasos 4–10: SQLAlchemy, Alembic, plantillas, login, tests y despliegue

## Strava

Uso personal con mis propios datos, dentro del acuerdo de uso de la API de Strava. Si algún día se abre a otros usuarios, hay que revisar esas condiciones.
