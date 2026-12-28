from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="LogicPy.Lab — Pydantic Models",
    description="Validação de entrada e saída com Pydantic no FastAPI.",
    version="1.0.0",
)

class FilmeEntrada(BaseModel):
    titulo: str = Field(min_length=1, max_length=100, description="Nome do filme")
    ano: int = Field(ge=1888, le=2030, description="Ano de Lançamento")
    nota: float = Field(ge=0.0, le=10.0, default=0.0, description="Nota de 0 a 10")

class FilmeSaida(FilmeEntrada):
    id: int
    mensagem: str

@app.post("/filmes", response_model=FilmeSaida, status_code=201)
def criar_filme(filme: FilmeEntrada) -> FilmeSaida:
    """Recebe e valida os dados de um filme via JSON."""
    return FilmeSaida(
        id=1,
        titulo=filme.titulo,
        ano=filme.ano,
        nota=filme.nota,
        mensagem="Filme validado com sucesso"
    )