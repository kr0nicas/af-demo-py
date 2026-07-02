# main.py — demo-py (Fase 2)
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"status": "demo-py OK"}
