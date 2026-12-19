# Pygame Fundamentals

First steps with Pygame: creating a window, working with colors, drawing
primitives, handling keyboard and mouse events, moving objects and limiting
the frame rate.

## Files

| File | Purpose |
|---|---|
| `window.py` | Creates a window, sets the caption, defines colors and fills the screen |
| `move_square.py` | Moves a square with the arrow keys and limits FPS with `Clock` |
| `change_color.py` | Changes the background color on `SPACE` / `ESCAPE` |
| `flag.py` | Draws a flag with polygon, circle and line |
| `draw_on_click.py` | Stores mouse click positions and draws circles |
| `key_event.py` | Closes the loop on `ESCAPE` (`KEYDOWN`) |
| `geometric_shapes.py` | Draws a rectangle, a circle and a line |

## Run

From the repository root:

```bash
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/window.py
```

Requires `pygame` (see [`requirements.txt`](../../requirements.txt)).
