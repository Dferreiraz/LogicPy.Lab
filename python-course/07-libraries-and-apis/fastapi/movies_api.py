import json
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

ARQUIVO_DADOS = Path(__file__).parent / "movies_db.json"

app = FastAPI(
    title="LogicPy.Lab — Movies API",
    description="API REST de catálogo de filmes e séries com persistência em JSON.",
    version="1.0.0",
)

class FilmePayload(BaseModel):
    titulo: str = Field(min_length=1, max_length=120, description="Título do filme ou série")
    genero: str = Field(min_length=1, max_length=50, description="Gênero principal")
    ano: int = Field(ge=1888, le=2030, description="Ano de lançamento")
    nota: float = Field(ge=0.0, le=10.0, default=0.0, description="Nota de 0 a 10")
    assistido: bool = Field(default=False, description="Se já foi assistido")

class Filme(FilmePayload):
    id: int

class StatusAssistidoPayload(BaseModel):
    assistido: bool

def carregar_filmes() -> list[Filme]:
    """Carrega os filmes do arquivo JSON local."""
    if not ARQUIVO_DADOS.exists():
        return []
    conteudo = ARQUIVO_DADOS.read_text(encoding="utf-8")
    if not conteudo.strip():
        return []
    dados = json.loads(conteudo)
    return [Filme(**item) for item in dados]

def salvar_filmes(filmes: list[Filme]) -> None:
    """Salva a lista de filmes no arquivo JSON local."""
    dados = [filme.model_dump() for filme in filmes]
    ARQUIVO_DADOS.write_text(
        json.dumps(dados, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

def proximo_id(filmes: list[Filme]) -> int:
    """Calcula o próximo ID disponível."""
    if not filmes:
        return 1
    return max(filme.id for filme in filmes) + 1

def buscar_indice(filmes: list[Filme], filme_id: int) -> int:
    """Retorna o índice do filme ou lança HTTP 404."""
    for indice, filme in enumerate(filmes):
        if filme.id == filme_id:
            return indice
    raise HTTPException(status_code=404, detail=f"Filme ID {filme_id} não encontrado.")

@app.get("/filmes", response_model=list[Filme])
def listar_filmes(
    genero: str | None = Query(default=None, description="Filtrar por gênero"),
    assistido: bool | None = Query(default=None, description="Filtrar por status"),
) -> list[Filme]:
    """Lista todos os filmes, com filtros opcionais por gênero e status."""
    filmes = carregar_filmes()

    if genero is not None:
        genero_lower = genero.strip().lower()
        filmes = [f for f in filmes if f.genero.lower() == genero_lower]

    if assistido is not None:
        filmes = [f for f in filmes if f.assistido == assistido]

    return filmes

@app.get("/filmes/{filme_id}", response_model=Filme)
def obter_filme(filme_id: int) -> Filme:
    """Obtém um filme específico pelo ID."""
    filmes = carregar_filmes()
    indice = buscar_indice(filmes, filme_id)
    return filmes[indice]

@app.post("/filmes", response_model=Filme, status_code=201)
def criar_filme(payload: FilmePayload) -> Filme:
    """Cadastra um novo filme e salva no arquivo JSON."""
    filmes = carregar_filmes()
    novo = Filme(id=proximo_id(filmes), **payload.model_dump())
    filmes.append(novo)
    salvar_filmes(filmes)
    return novo

@app.put("/filmes/{filme_id}", response_model=Filme)
def atualizar_filme(filme_id: int, payload: FilmePayload) -> Filme:
    """Atualiza todos os dados de um filme existente."""
    filmes = carregar_filmes()
    indice = buscar_indice(filmes, filme_id)
    atualizado = Filme(id=filme_id, **payload.model_dump())
    filmes[indice] = atualizado
    salvar_filmes(filmes)
    return atualizado

@app.patch("/filmes/{filme_id}/assistido", response_model=Filme)
def atualizar_status_assistido(
    filme_id: int, payload: StatusAssistidoPayload
) -> Filme:
    """Atualiza apenas o status de assistido de um filme."""
    filmes = carregar_filmes()
    indice = buscar_indice(filmes, filme_id)
    filme_atual = filmes[indice]
    atualizado = filme_atual.model_copy(update={"assistido": payload.assistido})
    filmes[indice] = atualizado
    salvar_filmes(filmes)
    return atualizado

@app.delete("/filmes/{filme_id}", status_code=204)
def remover_filme(filme_id: int) -> None:
    """Remove um filme do catálogo."""
    filmes = carregar_filmes()
    indice = buscar_indice(filmes, filme_id)
    filmes.pop(indice)
    salvar_filmes(filmes)