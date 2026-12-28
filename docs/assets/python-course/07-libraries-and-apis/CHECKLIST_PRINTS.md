# Checklist de Visual Proof — Módulo 07

Todos os arquivos listados abaixo **já existem** em
`docs/assets/module-07/<biblioteca>/` e foram capturados automaticamente a
partir da execução real dos scripts (saída de terminal, telas web via
navegador headless, janelas desktop e superfícies do Pygame). Os links dos
READMEs funcionam imediatamente.

Para **recapturar manualmente** alguma tela, execute os comandos a partir da
raiz do repositório com o `.venv` ativado (`.\.venv\Scripts\Activate.ps1`) e
salve o arquivo com o mesmo nome indicado na coluna **Arquivo**.

## Rich (`docs/assets/module-07/rich/`)

| Script a rodar | Tela / saída a capturar | Arquivo | Status |
|---|---|---|---|
| `python python-course/07-libraries-and-apis/rich/styled_output.py` | Saída completa com cores, mensagens de status e painel | `rich-styled-output.png` | Capturado |
| `python python-course/07-libraries-and-apis/rich/tables_and_progress.py` | Tabela de bibliotecas + barra de progresso em 100% | `rich-tables-and-progress.png` | Capturado |
| `python python-course/07-libraries-and-apis/rich/rich_extras.py` | As 5 seções: Tree, Syntax, Markdown, Columns e JSON | `rich-extras.png` | Capturado |
| `python python-course/07-libraries-and-apis/rich/terminal_dashboard.py` | Painel de estudos com tabela de projetos e progresso | `rich-terminal-dashboard.png` | Capturado |

## Requests (`docs/assets/module-07/requests/`)

| Script a rodar | Tela / saída a capturar | Arquivo | Status |
|---|---|---|---|
| `python python-course/07-libraries-and-apis/requests/basic_get.py` | Status HTTP, Content-Type e fato de gato | `requests-basic-get.png` | Capturado |
| `python python-course/07-libraries-and-apis/requests/query_and_errors.py` | Digitar `husky` e capturar a lista de 3 URLs | `requests-query-and-errors.png` | Capturado |
| `python python-course/07-libraries-and-apis/requests/post_and_session.py` | POST simulado e GET do post #1 | `requests-post-and-session.png` | Capturado |
| `python python-course/07-libraries-and-apis/requests/currency_monitor.py` | Digitar `100` e capturar a tabela de cotações | `requests-currency-monitor.png` | Capturado |

## FastAPI (`docs/assets/module-07/fastapi/`)

| Comando a rodar | Tela a capturar | Arquivo | Status |
|---|---|---|---|
| `cd python-course/07-libraries-and-apis/fastapi` + `uvicorn movies_api:app --reload` | Abrir `http://127.0.0.1:8000/docs` e capturar o Swagger com as rotas CRUD e Schemas | `fastapi-movies-api-docs.png` | Capturado |

## Streamlit (`docs/assets/module-07/streamlit/`)

| Script a rodar (na pasta `streamlit/`) | Tela a capturar | Arquivo | Status |
|---|---|---|---|
| `streamlit run basic_widgets.py` | Página "Widgets Básicos no Streamlit" com campos, selectbox e slider | `streamlit-basic-widgets.png` | Capturado |
| `streamlit run data_and_charts.py` | Métricas, tabela interativa e gráficos de barras/linhas carregados (aguardar renderizar) | `streamlit-data-and-charts.png` | Capturado |
| `streamlit run layout_and_state.py` | Sidebar, abas Contador/Anotações e métrica "Valor atual" | `streamlit-layout-and-state.png` | Capturado |
| `streamlit run movies_dashboard.py` | Dashboard com métricas e lista de filmes (suba antes a Movies API com `uvicorn movies_api:app --reload` e cadastre alguns filmes) | `streamlit-movies-dashboard.png` | Capturado |

## CustomTkinter (`docs/assets/module-07/customtkinter/`)

| Script a rodar | Tela a capturar | Arquivo | Status |
|---|---|---|---|
| `python python-course/07-libraries-and-apis/customtkinter/hello_window.py` | Janela "Hello CustomTkinter" com botão "Clique aqui" | `customtkinter-hello-window.png` | Capturado |
| `python python-course/07-libraries-and-apis/customtkinter/inputs_and_layout.py` | Card "Cadastro Rápido" (opcional: preencher e clicar em Confirmar) | `customtkinter-inputs-and-layout.png` | Capturado |
| `python python-course/07-libraries-and-apis/customtkinter/theme_and_tabs.py` | Abas "Controles" e "Aparência" com slider e seletor de tema | `customtkinter-theme-and-tabs.png` | Capturado |
| `python python-course/07-libraries-and-apis/customtkinter/password_studio.py` | Tela principal com senha gerada, barra de força, opções e histórico | `customtkinter-password-studio.png` | Capturado |

## Flet (`docs/assets/module-07/flet/`)

| Script a rodar (na pasta `flet/`) | Tela a capturar | Arquivo | Status |
|---|---|---|---|
| `flet run hello_flet.py` (ou `flet run --web hello_flet.py`) | Contador com valor `0` e botões `-` / `+` | `flet-hello-flet.png` | Capturado |
| `flet run controls_and_layout.py` | Card "Preferências no Flet" com nome, dropdown, checkbox e botão Confirmar | `flet-controls-and-layout.png` | Capturado |
| `flet run navigation_and_snack.py` | Tela "Início" com `NavigationBar` (Início, Explorar, Perfil) | `flet-navigation-and-snackbar.png` | Capturado |
| `flet run imc_calculator_app.py` | Calculadora de IMC (opcional: calcular ex. 72,5 kg e 1,75 m → 23,67 "Peso normal") | `flet-imc-calculator.png` | Capturado |

## Pygame (`docs/assets/module-07/pygame/`)

| Script a rodar (a partir da raiz) | Tela / estado a capturar | Arquivo | Status |
|---|---|---|---|
| `python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/window.py` | Janela 500×500 com fundo azul | `pygame-window.png` | Capturado |
| `.../01-pygame-fundamentals/change_color.py` | Pressionar `ESPAÇO` e capturar o fundo verde | `pygame-change-color.png` | Capturado |
| `.../01-pygame-fundamentals/flag.py` | Bandeira com losango, círculo e linha | `pygame-flag.png` | Capturado |
| `.../01-pygame-fundamentals/draw_on_click.py` | Clicar 3–5 vezes e capturar os círculos laranja | `pygame-draw-on-click.png` | Capturado |
| `.../01-pygame-fundamentals/geometric_shapes.py` | Retângulo, círculo e linha | `pygame-geometric-shapes.png` | Capturado |
| `.../01-pygame-fundamentals/move_square.py` | Pressionar setas para deslocar o quadrado | `pygame-move-square.png` | Capturado |
| `.../02-game-mechanics/shield.py` | Pressionar `ESPAÇO` e capturar a nave com escudo e HUD | `pygame-shield.png` | Capturado |
| `.../02-game-mechanics/golden_star.py` | Nave, estrelas comuns/douradas e placar | `pygame-golden-star.png` | Capturado |
| `.../02-game-mechanics/high_score.py` | HUD com Pontos e Recorde | `pygame-high-score.png` | Capturado |
| `.../02-game-mechanics/themes_and_colors.py` | Pressionar `2` ou `3` e capturar o tema trocado | `pygame-themes-and-colors.png` | Capturado |
| `.../03-advanced-mechanics/invulnerability.py` | HUD de vidas e status VULNERÁVEL/INVULNERÁVEL | `pygame-invulnerability.png` | Capturado |
| `.../03-advanced-mechanics/difficulty.py` | HUD com nível e meteoros | `pygame-difficulty.png` | Capturado |
| `.../03-advanced-mechanics/persistent_score.py` | HUD de pontos e recorde persistido | `pygame-persistent-score.png` | Capturado |
| `.../03-advanced-mechanics/game_states.py` | Menu inicial (ou pressionar `ENTER` para capturar jogando) | `pygame-game-states.png` | Capturado |
| `.../03-advanced-mechanics/sound_and_feedback.py` | Tela de jogo com HUD e textos de feedback | `pygame-sound-and-feedback.png` | Capturado |
| `python python-course/projects/guardiao-estelar/main.py` | Tela de menu inicial do Guardião Estelar | `pygame-guardiao-estelar-menu.png` | Capturado |
| `python python-course/projects/guardiao-estelar/main.py` | Pressionar `ENTER`, depois `ESPAÇO` e capturar a partida com escudo ativo | `pygame-guardiao-estelar-gameplay.png` | Capturado |

> **Observações:** capturas de terminal podem ser feitas com a janela em
> tamanho legível (fonte mono espaçada); capturas desktop exigem a janela em
> primeiro plano. Arquivos gerados em tempo de execução (`movies_db.json`,
> `guardiao-estelar/high_score.json`) não fazem parte de `docs/`.
