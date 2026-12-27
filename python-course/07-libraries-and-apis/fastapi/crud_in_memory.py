from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="LogicPy.Lab — CRUD em Memória",
    description="Operações GET, POST, PUT e DELETE em memória.",
    version="1.0.0",
)

class FilmePayload(BaseModel):
    titulo: str = Field(min_length=1, max_length=100)
    genero: str = Field(min_length=1, max_length=50)

class Filme(FilmePayload):
    id: int

filmes_db: list[Filme] = [
    Filme(id=1, titulo="Interestelar", genero="Ficção Científica"),
    Filme(id=2, titulo="A Origem", genero="Ação"),
]
proximo_id = 3

def buscar_indice_por_id(filme_id: int) -> int:
    """Encontra o índice de um filme na lista ou lança HTTP 404."""
    for indice, filme in enumerate(filmes_db):
        if filme.id == filme_id:
            return indice
    raise HTTPException(status_code=404, detail=f"Filme ID {filme_id} não encontrado.")

@app.get("/filmes", response_model=list[Filme])
def listar_filmes() -> list[Filme]:
    """Retorna todos os filmes cadastrados."""
    return filmes_db

@app.get("/filmes/{filme_id}", response_model=Filme)
def obter_filme(filme_id: int) -> Filme:
    """Retorna um filme específico pelo ID."""
    indice = buscar_indice_por_id(filme_id)
    return filmes_db[indice]

@app.post("/filmes", response_model=Filme, status_code=201)
def criar_filme(payload: FilmePayload) -> Filme:
    """Adiciona um novo filme à lista."""
    global proximo_id
    novo = Filme(id=proximo_id, titulo=payload.titulo, genero=payload.genero)
    proximo_id += 1
    filmes_db.append(novo)
    return novo

@app.put("/filmes/{filme_id}", response_model=Filme)
def atualizar_filme(filme_id: int, payload: FilmePayload) -> Filme:
    """Atualiza os dados de um filme existente."""
    indice = buscar_indice_por_id(filme_id)
    atualizado = Filme(id=filme_id, titulo=payload.titulo, genero=payload.genero)
    filmes_db[indice] = atualizado
    return atualizado

@app.delete("/filmes/{filme_id}", status_code=204)
def remover_filme(filme_id: int) -> None:
    """Remove um filme pelo ID."""
    indice = buscar_indice_por_id(filme_id)
    filmes_db.pop(indice)