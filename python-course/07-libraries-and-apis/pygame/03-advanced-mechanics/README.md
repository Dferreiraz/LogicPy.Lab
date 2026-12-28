# 03 - Advanced Mechanics

Autonomous study: five self-contained Pygame demos, each focused on one
mechanic that the final game (see `python-course/projects/guardiao-estelar/`)
combines. Every file runs on its own.

## Files

| File | Demonstrates | Controls |
|---|---|---|
| `invulnerability.py` | Post-hit invulnerability with the ship blinking and 3 lives | Arrow keys |
| `difficulty.py` | Level, meteor speed and meteor count growing over time | Arrow keys |
| `persistent_score.py` | Common (+10) and golden (+50) stars, JSON high score and a 2 s "new record" notice | Arrows, `R` resets |
| `game_states.py` | Menu, playing, paused and game over states | `ENTER`, `P`, `R` |
| `sound_and_feedback.py` | Synthesized sounds with silent fallback, mute `M`, floating text and damage flash | Arrows, `M` |

## Run

From the repository root, with `pygame` installed:

```bash
python python-course/07-libraries-and-apis/pygame/03-advanced-mechanics/invulnerability.py
```

Replace the file name with any other demo from the table.
