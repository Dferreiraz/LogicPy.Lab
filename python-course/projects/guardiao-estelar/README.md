# 🚀 Guardião Estelar

Jogo 2D em Pygame que consolida as mecânicas estudadas no módulo 07 do curso:
você pilota uma nave, coleta estrelas, desvia de meteoros e usa um escudo
temporizado para sobreviver.

## Mecânicas

- Nave detalhada (propulsor animado, asas, fuselagem e cabine) e
  meteoros rochosos com crateras desenhados proceduralmente.
- Movimento horizontal com limite de tela.
- Estrelas comuns (+10) e douradas raras (+50).
- Escudo de 3 s com 5 s de recarga, ativado com `ESPAÇO`.
- 3 vidas, invulnerabilidade de 1,5 s com a nave piscando após o dano.
- Dificuldade progressiva: a cada 15 s o nível sobe, os meteoros
  ficam mais rápidos e aparecem mais meteoros.
- Recorde persistido em `high_score.json`, com aviso único de
  "NOVO RECORDE".
- Máquina de estados: menu, jogando, pausado e game over.
- Sons sintetizados (com fallback silencioso), mute com `M`, textos
  flutuantes (`+10`, `+50`, `-1 VIDA`) e flash na tela ao levar dano.

## Controles

| Tecla | Ação |
|---|---|
| `←` / `→` | Mover a nave |
| `ESPAÇO` | Ativar o escudo (se estiver pronto) |
| `P` | Pausar / continuar |
| `M` | Ligar / desligar o som |
| `ENTER` ou `ESPAÇO` | Começar (no menu) |
| `R` | Reiniciar (no game over) |
| `ESC` | Sair no menu / voltar ao menu no game over |

## Estrutura

```text
guardiao-estelar/
├── main.py       # ponto de entrada
├── config.py     # constantes, cores, tempos e caminho do recorde
├── entities.py   # nave, meteoros e estrelas (criação e desenho)
├── storage.py    # leitura/escrita do recorde em JSON
├── audio.py      # sons sintetizados e controle de mute
├── ui.py         # HUD, menu, pausa e game over
├── game.py       # loop, estados e regras
└── README.md
```

## Pré-requisitos

- Python 3.11 ou superior.
- `pygame`.

## Como executar

A partir da raiz do repositório:

```bash
python -m pip install -r python-course/07-libraries-and-apis/requirements.txt
python python-course/projects/guardiao-estelar/main.py
```

> O recorde é gravado em `high_score.json`, na mesma pasta do jogo, e esse
> arquivo é ignorado pelo Git.

## Notas técnicas

- Todo o visual é procedural: não há imagens, fontes ou arquivos externos.
- As fontes usam `pygame.font.Font(None, ...)`, para funcionar igualmente no
  Windows e no Linux.
- O áudio é opcional: se o mixer não iniciar, o jogo continua sem som.
- Os desenhos da nave e dos meteoros vêm do material original do curso
  (`02-game-mechanics/shield.py`).

## Visual Proof (Screenshots)

![Menu inicial do Guardião Estelar com título, recorde e controles](../../../docs/assets/module-07/pygame/pygame-guardiao-estelar-menu.png)

![Partida do Guardião Estelar com HUD, escudo ativo, estrelas e meteoros](../../../docs/assets/module-07/pygame/pygame-guardiao-estelar-gameplay.png)

![Partida do Guardião Estelar pausada com overlay PAUSADO e instrução P para continuar](../../../docs/assets/projects/guardiao-estelar/guardiao-estelar-paused.png)
