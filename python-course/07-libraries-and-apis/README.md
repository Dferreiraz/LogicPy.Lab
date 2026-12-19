# 07 - Libraries and APIs

Pygame module - Python course lessons 12 to 14. Lesson 14 has no registered material.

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

## Files

| File | Purpose |
|---|---|
| `base/base.py` | Minimal Pygame skeleton: init, window, game loop and quit event |
| `01-pygame-fundamentals/window.py` | Creates a window, sets the caption, defines colors and fills the screen |
| `01-pygame-fundamentals/move_square.py` | Moves a square with the arrow keys and limits FPS with `Clock` |
| `01-pygame-fundamentals/change_color.py` | Changes the background color on `SPACE` / `ESCAPE` |
| `01-pygame-fundamentals/flag.py` | Draws a flag with polygon, circle and line |
| `01-pygame-fundamentals/draw_on_click.py` | Stores mouse click positions and draws circles |
| `01-pygame-fundamentals/key_event.py` | Closes the loop on `ESCAPE` (`KEYDOWN`) |
| `01-pygame-fundamentals/geometric_shapes.py` | Draws a rectangle, a circle and a line |
| `02-game-mechanics/shield.py` | Mini-game with ship, meteors, collision, lives and a timed shield |
| `02-game-mechanics/golden_star.py` | Item types with different values, rarity and score |
| `02-game-mechanics/high_score.py` | Tracks the session high score and resets it with `R` |
| `02-game-mechanics/themes_and_colors.py` | Switches color themes stored in a dictionary |

## Advanced mechanics (autonomous study)

`03-advanced-mechanics/` adds five self-contained demos: invulnerability,
progressive difficulty, persistent score, game states and sound/feedback.
See its [README](03-advanced-mechanics/README.md) for the file table.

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
