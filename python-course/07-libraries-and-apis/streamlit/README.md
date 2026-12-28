# Streamlit — Interfaces web com Python

Biblioteca do módulo **07 — Libraries and APIs**. O objetivo é construir
interfaces web interativas sem escrever HTML/JS: widgets, métricas, tabelas,
gráficos nativos, layout com colunas/abas/sidebar e estado de sessão.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `basic_widgets.py` | `text_input`, `selectbox`, `slider` e `button` com retorno `success`/`warning` |
| `data_and_charts.py` | Métricas, `dataframe`, `bar_chart` e `line_chart` com dados de estudo |
| `layout_and_state.py` | Sidebar, abas, colunas e `st.session_state` (contador e anotações) |
| **`movies_dashboard.py`** | **Mini-projeto de conclusão:** dashboard web que consome a Movies API (FastAPI) com filtros, cadastro, marcar assistido e remover filmes |

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install streamlit requests
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`
> (ou o launcher `py` apontando para o ambiente virtual).

```powershell
cd python-course/07-libraries-and-apis/streamlit
streamlit run basic_widgets.py
streamlit run data_and_charts.py
streamlit run layout_and_state.py
streamlit run movies_dashboard.py
```

> Os arquivos são páginas Streamlit: execute com `streamlit run`, não com
> `python arquivo.py`. A interface abre em <http://localhost:8501>.

### Dependência do mini-projeto

O `movies_dashboard.py` consome `http://127.0.0.1:8000`, portanto a Movies API
precisa estar rodando em outro terminal:

```powershell
# Terminal 1 — back-end
cd python-course/07-libraries-and-apis/fastapi
uvicorn movies_api:app --reload

# Terminal 2 — front-end
cd python-course/07-libraries-and-apis/streamlit
streamlit run movies_dashboard.py
```

## Visual Proof (Screenshots)

![Movies Dashboard em Streamlit com métricas, filtros, formulário de cadastro e lista de filmes](../../../docs/assets/module-07/streamlit/streamlit-movies-dashboard.png)

| Arquivo | Screenshot |
|---|---|
| `basic_widgets.py` | ![Página de widgets básicos do Streamlit com campo de nome, selectbox, slider e botão](../../../docs/assets/module-07/streamlit/streamlit-basic-widgets.png) |
| `data_and_charts.py` | ![Página de dados e gráficos com métricas, tabela interativa e gráficos de barras e linhas](../../../docs/assets/module-07/streamlit/streamlit-data-and-charts.png) |
| `layout_and_state.py` | ![Página de layout e session state com sidebar, abas e contador](../../../docs/assets/module-07/streamlit/streamlit-layout-and-state.png) |
