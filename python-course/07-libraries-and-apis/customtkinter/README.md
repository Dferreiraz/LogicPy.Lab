# CustomTkinter — Interfaces desktop modernas

Biblioteca do módulo **07 — Libraries and APIs**. O objetivo é criar janelas
desktop estilizadas (tema escuro/claro) com widgets modernos, layouts em
frames, abas, sliders e diálogos de estado, evoluindo aplicações CLI para GUI.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `hello_window.py` | Janela inicial com título, rótulo de status e botão com contador de cliques |
| `inputs_and_layout.py` | Card com `CTkFrame`, `CTkEntry`, `CTkOptionMenu` e `CTkCheckBox` exibindo o resumo do cadastro |
| `theme_and_tabs.py` | Abas com `CTkTabview`: slider de tamanho e troca de tema (`Dark`, `Light`, `System`) em tempo real |
| **`password_studio.py`** | **Mini-projeto de conclusão:** gerador de senhas seguro (`secrets`) com comprimento configurável, barra de força, cópia para a área de transferência e histórico da sessão |

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install customtkinter
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`
> (ou o launcher `py` apontando para o ambiente virtual).

```powershell
cd python-course/07-libraries-and-apis/customtkinter
python hello_window.py
python inputs_and_layout.py
python theme_and_tabs.py
python password_studio.py
```

> São aplicações desktop: cada comando abre uma janela própria e o script
> termina quando a janela é fechada.

## Visual Proof (Screenshots)

![Password Studio em CustomTkinter com senha gerada, barra de força, opções de caracteres, histórico e botão Gerar Nova Senha](../../../docs/assets/module-07/customtkinter/customtkinter-password-studio.png)

| Arquivo | Screenshot |
|---|---|
| `hello_window.py` | ![Janela Hello CustomTkinter com o botão Clique aqui](../../../docs/assets/module-07/customtkinter/customtkinter-hello-window.png) |
| `inputs_and_layout.py` | ![Formulário de Cadastro Rápido com campo de nome, menu de linguagem e checkbox](../../../docs/assets/module-07/customtkinter/customtkinter-inputs-and-layout.png) |
| `theme_and_tabs.py` | ![Janela com abas Controles e Aparência, slider e seletor de tema](../../../docs/assets/module-07/customtkinter/customtkinter-theme-and-tabs.png) |
