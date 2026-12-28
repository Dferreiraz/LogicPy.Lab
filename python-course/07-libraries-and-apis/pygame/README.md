# Pygame — Jogos 2D e gráficos

Biblioteca do módulo **07 — Libraries and APIs**. O objetivo é aprender
desenvolvimento de jogos 2D com Python: janela e loop de jogo, eventos de
teclado e mouse, desenho de primitivas, movimento e FPS, colisões, pontuação,
vidas, temas, dificuldade progressiva, estados de jogo, recorde persistente e
áudio sintetizado.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| [`01-pygame-fundamentals/`](01-pygame-fundamentals/README.md) | Primeiros passos: janela, cores, formas, eventos e movimento |
| [`02-game-mechanics/`](02-game-mechanics/README.md) | Mecânicas de jogo: colisão, vidas, escudo, itens, recorde e temas |
| [`03-advanced-mechanics/`](03-advanced-mechanics/README.md) | Estudo autônomo: invulnerabilidade, dificuldade, recorde em JSON, estados e som |
| [`base/`](base/README.md) | Esqueleto mínimo de uma aplicação Pygame |

O **mini-projeto de conclusão** do módulo é o jogo completo
[**Guardião Estelar**](../../projects/guardiao-estelar/README.md), que consolida
todas as mecânicas acima com menu, HUD, escudo, vidas e recorde persistente.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `base/base.py` | Esqueleto mínimo: `init`, janela, loop, evento `QUIT` e saída |
| `01-pygame-fundamentals/window.py` | Cria janela 500×500, define legenda e preenche o fundo |
| `01-pygame-fundamentals/move_square.py` | Move um quadrado com as setas e limita FPS com `Clock` |
| `01-pygame-fundamentals/change_color.py` | Troca a cor de fundo com `ESPAÇO` e `ESCAPE` |
| `01-pygame-fundamentals/flag.py` | Desenha uma bandeira com `polygon`, `circle` e `line` |
| `01-pygame-fundamentals/draw_on_click.py` | Armazena cliques do mouse e desenha círculos nas posições |
| `01-pygame-fundamentals/key_event.py` | Fecha o loop ao pressionar `ESCAPE` (`KEYDOWN`) |
| `01-pygame-fundamentals/geometric_shapes.py` | Desenha retângulo, círculo e linha |
| `02-game-mechanics/shield.py` | Mini-jogo com nave, meteoros, colisão, vidas e escudo temporizado (`ESPAÇO`) |
| `02-game-mechanics/golden_star.py` | Itens com tipos, raridade e valores diferentes (estrela comum +10, dourada +50) |
| `02-game-mechanics/high_score.py` | Recorde da sessão com aviso de novo recorde e reset por `R` |
| `02-game-mechanics/themes_and_colors.py` | Troca de temas de cor armazenados em dicionário (`1`, `2`, `3`) |
| `03-advanced-mechanics/invulnerability.py` | Invulnerabilidade de 1,5 s piscando a nave após levar dano |
| `03-advanced-mechanics/difficulty.py` | Nível, velocidade dos meteoros e quantidade crescendo com o tempo |
| `03-advanced-mechanics/persistent_score.py` | Estrelas comuns/douradas e recorde persistido em JSON |
| `03-advanced-mechanics/game_states.py` | Máquina de estados: menu, jogando, pausado e game over |
| `03-advanced-mechanics/sound_and_feedback.py` | Sons sintetizados com fallback silencioso, mute `M`, textos flutuantes e flash de dano |
| **`../../projects/guardiao-estelar/main.py`** | **Mini-projeto de conclusão:** jogo completo Guardião Estelar |

## Instalação e execução (Windows)

A partir da raiz do repositório:

```powershell
py -m venv .venv                 # apenas se o ambiente ainda não existir
.\.venv\Scripts\Activate.ps1
python -m pip install pygame
```

> Em Python 3.14+, caso não exista wheel do pacote `pygame` para a sua versão,
> instale `pygame-ce` (`python -m pip install pygame-ce`), que é compatível com
> `import pygame`. Sem ativar o `.venv`, use `.\.venv\Scripts\python.exe` no
> lugar de `python`.

```powershell
python python-course/07-libraries-and-apis/pygame/base/base.py
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/window.py
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/change_color.py
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/draw_on_click.py
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/flag.py
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/geometric_shapes.py
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/key_event.py
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/move_square.py
python python-course/07-libraries-and-apis/pygame/02-game-mechanics/golden_star.py
python python-course/07-libraries-and-apis/pygame/02-game-mechanics/high_score.py
python python-course/07-libraries-and-apis/pygame/02-game-mechanics/shield.py
python python-course/07-libraries-and-apis/pygame/02-game-mechanics/themes_and_colors.py
python python-course/07-libraries-and-apis/pygame/03-advanced-mechanics/difficulty.py
python python-course/07-libraries-and-apis/pygame/03-advanced-mechanics/game_states.py
python python-course/07-libraries-and-apis/pygame/03-advanced-mechanics/invulnerability.py
python python-course/07-libraries-and-apis/pygame/03-advanced-mechanics/persistent_score.py
python python-course/07-libraries-and-apis/pygame/03-advanced-mechanics/sound_and_feedback.py
python python-course/projects/guardiao-estelar/main.py
```

## Visual Proof (Screenshots)

![Menu inicial do jogo Guardião Estelar em Pygame](../../../docs/assets/module-07/pygame/pygame-guardiao-estelar-menu.png)

![Partida do Guardião Estelar com HUD, nave com escudo ativo, estrelas e meteoros](../../../docs/assets/module-07/pygame/pygame-guardiao-estelar-gameplay.png)

| Arquivo | Screenshot |
|---|---|
| `01-pygame-fundamentals/flag.py` | ![Bandeira desenhada com polígono, círculo e linha no Pygame](../../../docs/assets/module-07/pygame/pygame-flag.png) |
| `01-pygame-fundamentals/draw_on_click.py` | ![Cinco círculos laranja desenhados após cliques do mouse](../../../docs/assets/module-07/pygame/pygame-draw-on-click.png) |
| `02-game-mechanics/shield.py` | ![Nave com bolha de escudo azul e HUD de vidas e escudo ativo](../../../docs/assets/module-07/pygame/pygame-shield.png) |
| `02-game-mechanics/golden_star.py` | ![Nave, estrelas comuns e douradas descendo com placar de pontos](../../../docs/assets/module-07/pygame/pygame-golden-star.png) |
| `02-game-mechanics/themes_and_colors.py` | ![Tema Nebulosa aplicado com nave rosa e HUD de tema](../../../docs/assets/module-07/pygame/pygame-themes-and-colors.png) |
| `03-advanced-mechanics/game_states.py` | ![Tela de menu do demo de estados de jogo](../../../docs/assets/module-07/pygame/pygame-game-states.png) |

> As demais capturas (fundamentos, recorde, invulnerabilidade, dificuldade,
> som e recorde persistente) estão em
> [`docs/assets/module-07/pygame/`](../../../docs/assets/module-07/pygame/)
> e no [checklist de capturas](../../../docs/assets/module-07/CHECKLIST_PRINTS.md).
