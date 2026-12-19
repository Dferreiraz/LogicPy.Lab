# 07 - Libraries and APIs

This module is organized by library, starting with [`pygame/`](pygame/).
Pygame covers Python course lessons 12 to 14; lesson 14 has no registered
material. `requirements.txt` and this README stay at the module root so new
library folders can be added as siblings.

## What I learned

- Initializing Pygame and creating a window with `pygame.init()`, `display.set_mode()` and `display.set_caption()`
- The game loop and handling the `QUIT` event
- Colors as RGB tuples and named constants
- Drawing primitives with `pygame.draw`: `rect`, `circle`, `line`, `polygon` and `ellipse`
- Keyboard events (`KEYDOWN`, key constants) and continuous input with `key.get_pressed()`
- Mouse events (`MOUSEBUTTONDOWN`) and click coordinates
- Moving objects and limiting the frame rate with `Clock.tick(60)`
- `pygame.Rect` for position, collision detection (`colliderect`) and boundary clamping (`clamp_ip`)
- Rendering text with `SysFont` and `blit`
- Simple game state: score, lives, timers and high score
- Random spawning of objects
- Organizing data with lists and dictionaries (items and themes)

## Structure

```text
07-libraries-and-apis/
├── README.md
├── requirements.txt
└── pygame/
    ├── 01-pygame-fundamentals/
    ├── 02-game-mechanics/
    ├── 03-advanced-mechanics/
    └── base/
```

## Files

| File | Purpose |
|---|---|
| `pygame/base/base.py` | Minimal Pygame skeleton: init, window, game loop and quit event |
| `pygame/01-pygame-fundamentals/window.py` | Creates a window, sets the caption, defines colors and fills the screen |
| `pygame/01-pygame-fundamentals/move_square.py` | Moves a square with the arrow keys and limits FPS with `Clock` |
| `pygame/01-pygame-fundamentals/change_color.py` | Changes the background color on `SPACE` / `ESCAPE` |
| `pygame/01-pygame-fundamentals/flag.py` | Draws a flag with polygon, circle and line |
| `pygame/01-pygame-fundamentals/draw_on_click.py` | Stores mouse click positions and draws circles |
| `pygame/01-pygame-fundamentals/key_event.py` | Closes the loop on `ESCAPE` (`KEYDOWN`) |
| `pygame/01-pygame-fundamentals/geometric_shapes.py` | Draws a rectangle, a circle and a line |
| `pygame/02-game-mechanics/shield.py` | Mini-game with ship, meteors, collision, lives and a timed shield |
| `pygame/02-game-mechanics/golden_star.py` | Item types with different values, rarity and score |
| `pygame/02-game-mechanics/high_score.py` | Tracks the session high score and resets it with `R` |
| `pygame/02-game-mechanics/themes_and_colors.py` | Switches color themes stored in a dictionary |

## Advanced mechanics (autonomous study)

`pygame/03-advanced-mechanics/` adds five self-contained demos: invulnerability,
progressive difficulty, persistent score, game states and sound/feedback.
See its [README](pygame/03-advanced-mechanics/README.md) for the file table.

## Complete game

The final project lives in
[`python-course/projects/guardiao-estelar/`](../projects/guardiao-estelar/):
it consolidates the mechanics above into a playable game with menu, HUD,
shield, lives, difficulty and a persistent high score.

## Setup

```bash
pip install pygame
```

Dependencies are also listed in [`requirements.txt`](requirements.txt):

```bash
pip install -r requirements.txt
```
