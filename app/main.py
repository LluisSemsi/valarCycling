from fastapi import FastAPI
from sqlalchemy import text

from app.db import SessionDep

app = FastAPI()


@app.get("/")
def raiz() -> dict[str, str]:
    return {"mensaje": "Hola, ValarCycling"}


@app.get("/hola/{nombre}")
def hola(nombre: str, km: int | None = None) -> dict[str, str]:
    if km is not None:
        return {"mensaje": f"Hola, {nombre}. Hoy has hecho {km} km"}
    return {"mensaje": f"Hola, {nombre}"}


@app.get("/salud/bd")
def salud_bd(session: SessionDep) -> dict[str, str]:
    version = session.execute(text("SELECT version()")).scalar_one()
    return {"estado": "ok", "postgres": version}
