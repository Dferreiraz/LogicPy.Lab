# Flet — Aplicações multiplataforma em Python

Biblioteca do módulo **07 — Libraries and APIs**. O objetivo é criar
aplicações com interface moderna que rodam em desktop, navegador (web) e
mobile usando apenas Python: contadores, formulários, layouts, navegação entre
abas, notificações `SnackBar` e validação de formulários.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `hello_flet.py` | Contador interativo com `IconButton` de adicionar e remover |
| `controls_and_layout.py` | Formulário com `TextField`, `Dropdown`, `Checkbox` e card em `Container`/`Column` |
| `navigation_and_snack.py` | `NavigationBar` com três abas e notificações `SnackBar` ao trocar de tela |
| **`imc_calculator_app.py`** | **Mini-projeto de conclusão:** calculadora de IMC com validação de peso/altura, classificação por cor, histórico das últimas medições e suporte a desktop e web |

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install flet
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`
> (ou o launcher `py` apontando para o ambiente virtual).

```powershell
cd python-course/07-libraries-and-apis/flet

flet run hello_flet.py
flet run controls_and_layout.py
flet run navigation_and_snack.py
flet run imc_calculator_app.py
```

Para abrir no navegador, utilize `--web`:

```powershell
flet run --web hello_flet.py
flet run --web controls_and_layout.py
flet run --web navigation_and_snack.py
flet run --web imc_calculator_app.py
```

> Também é possível executar com `python arquivo.py`, que chama `ft.run(main)`
> diretamente no modo desktop.

## Visual Proof (Screenshots)

![Calculadora de IMC em Flet com campos de peso e altura, botões Calcular e Limpar, card de resultado e histórico](../../../docs/assets/module-07/flet/flet-imc-calculator.png)

| Arquivo | Screenshot |
|---|---|
| `hello_flet.py` | ![Contador com Flet exibindo o valor 0 entre botões de menos e mais](../../../docs/assets/module-07/flet/flet-hello-flet.png) |
| `controls_and_layout.py` | ![Formulário Preferências no Flet com nome, dropdown de plataforma, checkbox e botão Confirmar](../../../docs/assets/module-07/flet/flet-controls-and-layout.png) |
| `navigation_and_snack.py` | ![Tela Início do app Flet com barra de navegação para Início, Explorar e Perfil](../../../docs/assets/module-07/flet/flet-navigation-and-snackbar.png) |
