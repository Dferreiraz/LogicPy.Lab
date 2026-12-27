from  fastapi import FastAPI

app = FastAPI(
    title="LogicPy.Lab - Hello FastAPI",
    description="Primeiros passos com rotas GET, path params e query params.",
    version="1.0.0"
)

@app.get("/")
def raiz() -> dict[str, str]:
    """Retorna uma mensagem simples de boas-vindas."""
    return {"mensagem": "bem-vindo à sua primeira API com FastAPI!"}

@app.get("/itens/{item_id}")
def ler_item(item_id: int) -> dict[str, int | str]:
    """Lê um item pelo ID informado na URL."""
    return {"item_id": item_id, "status": "encontrado"}

@app.get("/buscar")
def buscar_filmes(q: str | None = None, limite: int = 10) -> dict[str, str | int | None]:
    """Demonstra query parameters opcionais e com valor padrão."""
    return {"consulta": q, "limite": limite}