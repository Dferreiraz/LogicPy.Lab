# FastAPI — Criação de APIs REST

Framework do módulo **07 — Libraries and APIs**. O objetivo é criar APIs com
rotas HTTP, parâmetros de rota e query, validação de dados com Pydantic,
documentação automática (Swagger/OpenAPI), CRUD em memória e persistência em
JSON.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `hello_fastapi.py` | Primeira API: `GET /`, path param `/itens/{item_id}` e query params em `/buscar` |
| `pydantic_models.py` | Modelos `FilmeEntrada`/`FilmeSaida` com `Field` para validar e documentar `POST /filmes` |
| `crud_in_memory.py` | CRUD completo em memória: `GET`, `POST`, `PUT` e `DELETE` em `/filmes` com `HTTPException` 404 |
| **`movies_api.py`** | **Mini-projeto de conclusão:** Movies API com CRUD persistido em `movies_db.json`, filtros `genero`/`assistido` e `PATCH /filmes/{filme_id}/assistido` |

O arquivo `movies_db.json` é criado automaticamente na pasta do módulo na
primeira escrita feita pela `movies_api.py`.

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install fastapi "uvicorn[standard]"
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`
> (ou o launcher `py` apontando para o ambiente virtual).

```powershell
cd python-course/07-libraries-and-apis/fastapi

uvicorn hello_fastapi:app --reload
uvicorn pydantic_models:app --reload
uvicorn crud_in_memory:app --reload
uvicorn movies_api:app --reload
```

> Alternativa equivalente: `python -m uvicorn movies_api:app --reload`.
> Rode um app por vez na porta padrão `8000` e abra a documentação
> interativa em <http://127.0.0.1:8000/docs> (ou `/redoc`).

### Endpoints da Movies API

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/filmes` | Lista filmes; aceita filtros opcionais `genero` e `assistido` |
| `GET` | `/filmes/{filme_id}` | Obtém um filme pelo ID |
| `POST` | `/filmes` | Cadastra um filme e salva no JSON |
| `PUT` | `/filmes/{filme_id}` | Atualiza todos os dados de um filme |
| `PATCH` | `/filmes/{filme_id}/assistido` | Alterna apenas o status de assistido |
| `DELETE` | `/filmes/{filme_id}` | Remove um filme do catálogo |

## Visual Proof (Screenshots)

![Documentação Swagger da Movies API com rotas GET, POST, PUT, PATCH e DELETE para filmes](../../../docs/assets/module-07/fastapi/fastapi-movies-api-docs.png)

> Os screenshots das telas web são servidos pelo `uvicorn`; consulte o
> [checklist de capturas](../../../docs/assets/module-07/CHECKLIST_PRINTS.md)
> para recapturar.
