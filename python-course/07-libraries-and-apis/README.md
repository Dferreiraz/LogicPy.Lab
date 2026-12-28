# 07 — Libraries and APIs

Módulo do curso de Python focado em **bibliotecas externas, dependências e
APIs**. A base do curso começa com **Pygame** (jogos 2D) e o aprofundamento
autônomo explora **Rich**, **Requests**, **FastAPI**, **Streamlit**,
**CustomTkinter** e **Flet**, cada biblioteca com exemplos progressivos e um
mini-projeto de conclusão.

## Bibliotecas do módulo

| Biblioteca | Foco | Mini-projeto de conclusão | Dependências |
|---|---|---|---|
| [**Pygame**](pygame/README.md) | Jogos 2D, eventos, colisões e áudio | [Guardião Estelar](../projects/guardiao-estelar/README.md) | `pygame` |
| [**Rich**](rich/README.md) | Terminal estilizado, tabelas e progresso | `rich/terminal_dashboard.py` | `rich` |
| [**Requests**](requests/README.md) | Consumo de APIs HTTP | `requests/currency_monitor.py` | `requests`, `rich` |
| [**FastAPI**](fastapi/README.md) | APIs REST, Pydantic e OpenAPI | `fastapi/movies_api.py` | `fastapi`, `uvicorn` |
| [**Streamlit**](streamlit/README.md) | Interfaces web e dashboards | `streamlit/movies_dashboard.py` | `streamlit`, `requests` |
| [**CustomTkinter**](customtkinter/README.md) | Interfaces desktop modernas | `customtkinter/password_studio.py` | `customtkinter` |
| [**Flet**](flet/README.md) | Apps multiplataforma (desktop/web) | `flet/imc_calculator_app.py` | `flet` |

## Estrutura

```text
07-libraries-and-apis/
├── README.md
├── requirements.txt
├── pygame/
│   ├── 01-pygame-fundamentals/
│   ├── 02-game-mechanics/
│   ├── 03-advanced-mechanics/
│   └── base/
├── rich/
├── requests/
├── fastapi/
├── streamlit/
├── customtkinter/
└── flet/
```

Os screenshots do módulo ficam em
[`docs/assets/module-07/`](../../docs/assets/module-07/), com o passo a passo
de recaptura em [`CHECKLIST_PRINTS.md`](../../docs/assets/module-07/CHECKLIST_PRINTS.md).

## Instalação (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1

# Instalação completa de todas as bibliotecas do módulo
python -m pip install pygame rich requests fastapi "uvicorn[standard]" streamlit customtkinter flet
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`
> (ou o launcher `py` apontando para o ambiente virtual).
> O `requirements.txt` da pasta mantém a dependência histórica do curso
> (`pygame`); cada README de biblioteca traz o comando de instalação específico.

## Execução dos mini-projetos

```powershell
# Rich
python python-course/07-libraries-and-apis/rich/terminal_dashboard.py

# Requests + Rich
python python-course/07-libraries-and-apis/requests/currency_monitor.py

# FastAPI (a partir da pasta fastapi)
cd python-course/07-libraries-and-apis/fastapi
uvicorn movies_api:app --reload

# Streamlit (com a Movies API rodando em outro terminal)
cd python-course/07-libraries-and-apis/streamlit
streamlit run movies_dashboard.py

# CustomTkinter
python python-course/07-libraries-and-apis/customtkinter/password_studio.py

# Flet (desktop ou web)
flet run python-course/07-libraries-and-apis/flet/imc_calculator_app.py
flet run --web python-course/07-libraries-and-apis/flet/imc_calculator_app.py

# Pygame — jogo completo
python python-course/projects/guardiao-estelar/main.py
```

## Conteúdos estudados

- **Pygame:** janela, loop de jogo, eventos de teclado/mouse, primitivas,
  movimento, FPS, colisões, pontuação, vidas, escudo, temas, dificuldade,
  estados de jogo, som e recorde persistente.
- **Rich:** estilos e cores no terminal, painéis, tabelas, barras de progresso,
  árvores, código destacado, Markdown, colunas e JSON.
- **Requests:** GET/POST, path e query params, sessões, headers, timeout e
  tratamento de erros HTTP/conexão.
- **FastAPI:** rotas, parâmetros, modelos Pydantic, CRUD, filtros, códigos HTTP
  e documentação Swagger/OpenAPI.
- **Streamlit:** widgets, métricas, dados/gráficos, layout, `session_state` e
  consumo de API.
- **CustomTkinter:** janelas, frames, entradas, menus, checkboxes, abas,
  sliders, temas e clipboard.
- **Flet:** controles, layouts, navegação, `SnackBar`, validação e execução
  desktop/web.

## Visual Proof (Screenshots)

| Biblioteca | Mini-projeto |
|---|---|
| Rich | <img src="../../docs/assets/module-07/rich/rich-terminal-dashboard.png" alt="Painel de estudos no terminal gerado com Rich" width="360"> |
| Requests | <img src="../../docs/assets/module-07/requests/requests-currency-monitor.png" alt="Monitor de cotações em tempo real no terminal com tabela Rich" width="360"> |
| FastAPI | <img src="../../docs/assets/module-07/fastapi/fastapi-movies-api-docs.png" alt="Documentação Swagger da Movies API com rotas CRUD" width="360"> |
| Streamlit | <img src="../../docs/assets/module-07/streamlit/streamlit-movies-dashboard.png" alt="Movies Dashboard em Streamlit consumindo a Movies API" width="360"> |
| CustomTkinter | <img src="../../docs/assets/module-07/customtkinter/customtkinter-password-studio.png" alt="Password Studio em CustomTkinter com barra de força de senha" width="360"> |
| Flet | <img src="../../docs/assets/module-07/flet/flet-imc-calculator.png" alt="Calculadora de IMC em Flet" width="360"> |
| Pygame | <img src="../../docs/assets/module-07/pygame/pygame-guardiao-estelar-gameplay.png" alt="Partida do jogo Guardião Estelar em Pygame" width="360"> |

Cada biblioteca possui uma seção **Visual Proof (Screenshots)** em seu README
com as telas adicionais.
