from pathlib import Path
from typing import Annotated

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field, StringConstraints

app = FastAPI(title="Lumara · Planejador de estudos")
Topic = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]


class Pedido(BaseModel):
    topicos: list[Topic] = Field(min_length=1, max_length=12)
    sessoes: int = Field(ge=1, le=12, strict=True)
    minutos: int = Field(ge=15, le=120, strict=True)


class Sessao(BaseModel):
    numero: int
    topico: str
    atividade: str
    minutos: int


class Plano(BaseModel):
    total_minutos: int
    sessoes: list[Sessao]


@app.get("/", response_class=HTMLResponse)
def inicio():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")


@app.post("/plano", response_model=Plano)
def criar_plano(pedido: Pedido):
    sessoes = []
    for i in range(pedido.sessoes):
        topico = pedido.topicos[i % len(pedido.topicos)]
        atividade = "Estudo inicial" if i < len(pedido.topicos) else "Revisão e exercícios"
        sessoes.append(Sessao(numero=i + 1, topico=topico, atividade=atividade, minutos=pedido.minutos))
    return Plano(total_minutos=pedido.sessoes * pedido.minutos, sessoes=sessoes)
