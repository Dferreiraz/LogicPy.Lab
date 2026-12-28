# Projetos do Curso

Projetos integradores desenvolvidos ao longo do curso de Programação em Python
do SENAI Frederico Jacob, consolidando os conceitos estudados nos módulos.

## Projetos

| Projeto | Descrição | Tecnologias |
|---|---|---|
| [**Guardião Estelar**](guardiao-estelar/README.md) | Jogo 2D completo que reúne as mecânicas do módulo 07: nave, estrelas comuns e douradas, meteoros, escudo, vidas, níveis, estados de jogo, som e recorde persistido em JSON | Python, Pygame |

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install pygame
python python-course/projects/guardiao-estelar/main.py
```

> Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no lugar de `python`.
> Em Python 3.14+, se necessário, instale `pygame-ce` (compatível com
> `import pygame`). O recorde é gravado em `guardiao-estelar/high_score.json`,
> arquivo local ignorado pelo Git.

## Visual Proof (Screenshots)

![Menu inicial do Guardião Estelar com título, recorde e instruções de controle](../../docs/assets/module-07/pygame/pygame-guardiao-estelar-menu.png)

![Partida do Guardião Estelar com HUD de pontos, recorde, vidas, nível, escudo e som](../../docs/assets/module-07/pygame/pygame-guardiao-estelar-gameplay.png)

![Partida do Guardião Estelar pausada com overlay PAUSADO e instrução P para continuar](../../docs/assets/projects/guardiao-estelar/guardiao-estelar-paused.png)

> Capturas adicionais e o índice geral de imagens ficam em [`docs/assets/projects/`](../../docs/assets/projects/README.md) e [`docs/assets/README.md`](../../docs/assets/README.md).
