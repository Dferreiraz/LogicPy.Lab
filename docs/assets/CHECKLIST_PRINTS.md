# Checklist de Visual Proof — LogicPy.Lab

Índice de todas as capturas de tela do repositório. As imagens em
`docs/assets/python-course/`, `docs/assets/practice-projects/` e
`docs/assets/projects/` foram geradas a partir da execução real dos scripts
(com entradas de teste via `stdin`/input simulado quando necessário) e cada
README aponta para os arquivos com links relativos validados.

Para recapturar manualmente, ative o `.venv` na raiz do repositório
(`.\.venv\Scripts\Activate.ps1`) e execute o comando indicado. Os arquivos da
pasta [`module-07/`](module-07/) têm o passo a passo próprio em
[`module-07/CHECKLIST_PRINTS.md`](module-07/CHECKLIST_PRINTS.md).

## Resumo

| Área | Prints | Pasta |
|---|---:|---|
| `python-course/` (módulos 00 a 06) | 21 | [`python-course/`](python-course/) |
| `practice-projects/` | 4 | [`practice-projects/`](practice-projects/) |
| `projects/` (novo print de pausa) | 1 | [`projects/`](projects/) |
| `personal-projects/` | 0 | [`personal-projects/`](personal-projects/) |
| `module-07/` (já existente) | 38 | [`module-07/`](module-07/) |
| **Total** | **64** | |

## python-course — Módulos 00 a 06

### 00 — Environment Setup (3)

| Script (a partir da raiz) | Tela / saída capturada | Arquivo |
|---|---|---|
| `python python-course/00-environment-setup/welcome_banner.py` | Banner de ambiente pronto e checklist com `[ ok ]` | [`00-welcome-banner.png`](python-course/00-environment-setup/00-welcome-banner.png) |
| `python python-course/00-environment-setup/version_python.py` | `sys.version` e `platform.python_version()` | [`00-version-python.png`](python-course/00-environment-setup/00-version-python.png) |
| `python python-course/00-environment-setup/find_python.py` | Caminho do interpretador via `sys.executable` | [`00-find-python.png`](python-course/00-environment-setup/00-find-python.png) |

### 01 — Fundamentals (3)

| Script | Tela / saída capturada | Arquivo |
|---|---|---|
| `python python-course/01-fundamentals/arithmetic-operators/arithmetic_operators.py` | Operações aritméticas: soma, subtração, multiplicação, potência, divisões e resto | [`01-arithmetic-operators.png`](python-course/01-fundamentals/01-arithmetic-operators.png) |
| `python python-course/01-fundamentals/boolean-operators/truth_table_and.py` | Tabela verdade do operador `and` | [`01-truth-table-and.png`](python-course/01-fundamentals/01-truth-table-and.png) |
| `python python-course/01-fundamentals/variables-and-types/save_value.py` | Variáveis `str`, `int`, `float` e `bool` com f-strings e `type()` | [`01-save-value.png`](python-course/01-fundamentals/01-save-value.png) |

### 02 — Control Flow (3)

| Script | Entradas de teste | Tela / saída capturada | Arquivo |
|---|---|---|---|
| `python python-course/02-control-flow/challenge/conditional_python_challenge.py` | `Ana`, `III`, `4` | Desconto de 10% sobre mensalidade de R$ 80,00 → R$ 72,00 | [`02-conditional-challenge.png`](python-course/02-control-flow/02-conditional-challenge.png) |
| `python python-course/02-control-flow/loops/multiplication_table_while.py` | `7` | Tabuada do 7 gerada com `while` | [`02-multiplication-table.png`](python-course/02-control-flow/02-multiplication-table.png) |
| `python python-course/02-control-flow/match-case/calculator_match.py` | `12.5`, `4`, `*` | Calculadora com `match/case` → `50.0` | [`02-calculator-match.png`](python-course/02-control-flow/02-calculator-match.png) |

### 03 — Data Structures (3)

| Script | Entradas de teste | Tela / saída capturada | Arquivo |
|---|---|---|---|
| `python python-course/03-data-structures/lists/list_of_numbers.py` | — | Soma, maior, menor e média de uma lista | [`03-list-of-numbers.png`](python-course/03-data-structures/03-list-of-numbers.png) |
| `python python-course/03-data-structures/lists/average_calculation.py` | `4`, `8.5`, `7.0`, `9.0`, `6.5` | Lista de notas e média `7.75` | [`03-average-calculation.png`](python-course/03-data-structures/03-average-calculation.png) |
| `python python-course/03-data-structures/dictionaries/agenda.py` | — | Agenda de contatos com nome e telefone | [`03-agenda.png`](python-course/03-data-structures/03-agenda.png) |

### 04 — Functions (3)

| Script | Entradas de teste | Tela / saída capturada | Arquivo |
|---|---|---|---|
| `python python-course/04-functions/calculator_with_function.py` | `18`, `6`, `/` | Calculadora com uma função por operação → `3.0` | [`04-calculator-with-function.png`](python-course/04-functions/04-calculator-with-function.png) |
| `python python-course/04-functions/print_vs_return.py` | — | Diferença entre `print` e `return` | [`04-print-vs-return.png`](python-course/04-functions/04-print-vs-return.png) |
| `python python-course/04-functions/scope/scope_in_practice.py` | — | Escopo aplicado à divisão de conta com taxa de serviço | [`04-scope-in-practice.png`](python-course/04-functions/04-scope-in-practice.png) |

### 05 — Error Handling (3)

| Script | Entradas de teste | Tela / saída capturada | Arquivo |
|---|---|---|---|
| `python python-course/05-error-handling/safe_calculator.py` | `45`, `0` | `ZeroDivisionError` tratado | [`05-safe-calculator.png`](python-course/05-error-handling/05-safe-calculator.png) |
| `python python-course/05-error-handling/valid_age.py` | `dezoito`, `21` | Erro tratado e repetição até idade válida | [`05-valid-age.png`](python-course/05-error-handling/05-valid-age.png) |
| `python python-course/05-error-handling/custom_error.py` | — | `raise ValueError` com idade negativa | [`05-custom-error.png`](python-course/05-error-handling/05-custom-error.png) |

### 06 — Files and Data (3)

| Script | Entradas / preparo | Tela / saída capturada | Arquivo |
|---|---|---|---|
| `python python-course/06-files-and-data/save_multiple_grades.py` | `3`, `8.5`, `7.0`, `9.0` | Gravação de três notas em `notas.txt` | [`06-save-multiple-grades.png`](python-course/06-files-and-data/06-save-multiple-grades.png) |
| `python python-course/06-files-and-data/file_average.py` | `notas.txt` com `8.5`, `7.0`, `9.0` | Leitura das notas e cálculo da média | [`06-file-average.png`](python-course/06-files-and-data/06-file-average.png) |
| `python python-course/06-files-and-data/file_agenda.py` | `1`, `Ana`, `99999-8888`, `1`, `Bruno`, `98888-7777`, `2`, `3` | Menu salvando e listando contatos em `agenda.txt` | [`06-file-agenda.png`](python-course/06-files-and-data/06-file-agenda.png) |

## practice-projects (4)

| Script (a partir da raiz) | Entradas de teste | Tela / saída capturada | Arquivo |
|---|---|---|---|
| `python practice-projects/atm/main.py` | `2`, `250.50`, `1`, `4` | Depósito, consulta de saldo e saída do caixa eletrônico | [`atm/atm-simulator.png`](practice-projects/atm/atm-simulator.png) |
| `python practice-projects/guessing-game/main.py` | `50`, `25`, `42`, `n` | Dicas de maior/menor e acerto em 3 tentativas | [`guessing-game/guessing-game.png`](practice-projects/guessing-game/guessing-game.png) |
| `python practice-projects/password-manager/main.py` | `3`, `16`, `s` | Três senhas geradas com 16 caracteres e símbolos | [`password-manager/password-manager.png`](practice-projects/password-manager/password-manager.png) |
| `python practice-projects/tic-tac-toe/main.py` | `1`, `4`, `2`, `5`, `3`, `n` | Partida completa vencida por `X` | [`tic-tac-toe/tic-tac-toe.png`](practice-projects/tic-tac-toe/tic-tac-toe.png) |

## projects (1 novo)

| Script | Estado capturado | Arquivo |
|---|---|---|
| `python python-course/projects/guardiao-estelar/main.py` (`ENTER`, depois `P`) | Partida pausada com overlay **PAUSADO** | [`guardiao-estelar/guardiao-estelar-paused.png`](projects/guardiao-estelar/guardiao-estelar-paused.png) |

> Menu e gameplay do Guardião Estelar já estão em
> [`module-07/pygame/pygame-guardiao-estelar-menu.png`](module-07/pygame/pygame-guardiao-estelar-menu.png)
> e [`module-07/pygame/pygame-guardiao-estelar-gameplay.png`](module-07/pygame/pygame-guardiao-estelar-gameplay.png).

## personal-projects (0)

Nenhum projeto pessoal implementado ainda. A pasta
[`personal-projects/`](personal-projects/README.md) está preparada para receber
uma subpasta por projeto quando houver capturas.

## module-07 — referência (38 já existentes)

Todos os 38 arquivos estão listados em
[`module-07/CHECKLIST_PRINTS.md`](module-07/CHECKLIST_PRINTS.md) e
permanecem intactos nesta etapa:

| Subpasta | Prints | Arquivos |
|---|---:|---|
| [`module-07/rich/`](module-07/rich/) | 4 | `rich-styled-output.png`, `rich-tables-and-progress.png`, `rich-extras.png`, `rich-terminal-dashboard.png` |
| [`module-07/requests/`](module-07/requests/) | 4 | `requests-basic-get.png`, `requests-query-and-errors.png`, `requests-post-and-session.png`, `requests-currency-monitor.png` |
| [`module-07/fastapi/`](module-07/fastapi/) | 1 | `fastapi-movies-api-docs.png` |
| [`module-07/streamlit/`](module-07/streamlit/) | 4 | `streamlit-basic-widgets.png`, `streamlit-data-and-charts.png`, `streamlit-layout-and-state.png`, `streamlit-movies-dashboard.png` |
| [`module-07/customtkinter/`](module-07/customtkinter/) | 4 | `customtkinter-hello-window.png`, `customtkinter-inputs-and-layout.png`, `customtkinter-theme-and-tabs.png`, `customtkinter-password-studio.png` |
| [`module-07/flet/`](module-07/flet/) | 4 | `flet-hello-flet.png`, `flet-controls-and-layout.png`, `flet-navigation-and-snackbar.png`, `flet-imc-calculator.png` |
| [`module-07/pygame/`](module-07/pygame/) | 17 | `pygame-window.png`, `pygame-change-color.png`, `pygame-flag.png`, `pygame-draw-on-click.png`, `pygame-geometric-shapes.png`, `pygame-move-square.png`, `pygame-shield.png`, `pygame-golden-star.png`, `pygame-high-score.png`, `pygame-themes-and-colors.png`, `pygame-invulnerability.png`, `pygame-difficulty.png`, `pygame-persistent-score.png`, `pygame-game-states.png`, `pygame-sound-and-feedback.png`, `pygame-guardiao-estelar-menu.png`, `pygame-guardiao-estelar-gameplay.png` |

## Validação de links

A validação final confere todos os links de imagem e links relativos nos
READMEs atualizados e neste checklist. Resultado registrado no resumo final da
entrega (0 links quebrados).
