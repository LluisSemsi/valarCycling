import psycopg
from fastapi import FastAPI

from app.config import get_settings

app = FastAPI()


@app.get("/")
def raiz() -> dict[str, str]:
    return {"mensaje": "Hola, ValarCycling"}


@app.get("/hola/{nombre}")
def hola(nombre: str, km: int | None = None) -> dict[str, str]:
    if km is not None:
        return {"mensaje": f"Hola, {nombre}. Hoy has hecho {km} km"}
    return {"mensaje": f"Hola, {nombre}"}


# --- Nuevo en el paso 3 ---
@app.get("/salud/bd")
def salud_bd() -> dict[str, str]:
    settings = get_settings()
    with psycopg.connect(settings.database_url) as conn:
        fila = conn.execute("SELECT version()").fetchone()
    return {"estado": "ok", "postgres": fila[0]}
