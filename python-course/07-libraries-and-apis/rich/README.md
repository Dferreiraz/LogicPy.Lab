# Rich — Terminal estilizado

Biblioteca do módulo **07 — Libraries and APIs**. O objetivo é formatar a saída
no terminal com cores, estilos, painéis, tabelas, barras de progresso e
renderização de árvores, código, Markdown e JSON.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `styled_output.py` | Cores, estilos (`bold`, `italic`) e `Panel` para mensagens de status |
| `tables_and_progress.py` | `Table` com bibliotecas do módulo e progresso animado com `track` |
| `rich_extras.py` | `Tree`, `Syntax`, `Markdown`, `Columns` e `console.print_json` |
| **`terminal_dashboard.py`** | **Mini-projeto de conclusão:** painel de estudos com `Panel`, `Table` e `Progress` animada |

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install rich
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`
> (ou o launcher `py` apontando para o ambiente virtual).

```powershell
cd python-course/07-libraries-and-apis/rich
python styled_output.py
python tables_and_progress.py
python rich_extras.py
python terminal_dashboard.py
```

## Visual Proof (Screenshots)

![Painel de estudos no terminal com tabela de projetos e barra de progresso gerado por terminal_dashboard.py](../../../docs/assets/module-07/rich/rich-terminal-dashboard.png)

| Arquivo | Screenshot |
|---|---|
| `styled_output.py` | ![Saída do terminal com mensagens coloridas e painel estilizado do Rich](../../../docs/assets/module-07/rich/rich-styled-output.png) |
| `tables_and_progress.py` | ![Tabela de bibliotecas do módulo 07 e barra de progresso do Rich](../../../docs/assets/module-07/rich/rich-tables-and-progress.png) |
| `rich_extras.py` | ![Árvore de pastas, código Python, Markdown, colunas e JSON formatados pelo Rich](../../../docs/assets/module-07/rich/rich-extras.png) |
