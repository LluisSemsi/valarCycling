from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def raiz() -> dict[str, str]:
    return {"mensaje": "Holaaaa, ValarCycling"}


@app.get("/hola/{nombre}")
def hola(nombre: str, km: int | None = None) -> dict[str, str]:
    if km is not None:
        return {"mensaje": f"Holaaa, {nombre}. Hoy {km} km"}
    return {"mensaje": f"Holaa, {nombre}"}
