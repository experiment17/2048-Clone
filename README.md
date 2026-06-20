[README.md](https://github.com/user-attachments/files/29156017/README.md)
# 2048 Clone

A desktop implementation of the classic [2048](https://play2048.co/) puzzle game, built with Python and Tkinter. Slide numbered tiles on a 4×4 grid, combine matching values, and try to reach the **2048** tile.

## Requirements

- Python 3.x
- Tkinter (included with most Python installations on Linux, macOS, and Windows)

No third-party packages are required beyond the standard library.

## How to Run

```bash
python 2048Clone.py
```

Use the **arrow keys** to move tiles:

| Key | Action |
|-----|--------|
| ← | Move left |
| → | Move right |
| ↑ | Move up |
| ↓ | Move down |

## How to Play

1. At the start, two random tiles appear on the board (each is either **2** or **4**).
2. After every valid move, a new tile is added to a random empty cell (90% chance of **2**, 10% chance of **4**).
3. When two tiles with the same number touch, they merge into one tile with double the value. The merged value is added to your score.
4. You **win** when a **2048** tile appears on the board.
5. **Game over** when the grid is full and no adjacent tiles can merge.

When you win or lose, a popup appears with a **Play Again** button to reset the game.

## Project Structure

The entire game lives in a single file: `2048Clone.py`.

```
2048Clone.py
├── Constants (grid size, colors, fonts)
└── Game2048 class
    ├── UI setup (window, score label, canvas)
    ├── Board state (4×4 grid of integers, 0 = empty)
    ├── Rendering
    ├── Movement logic
    ├── Win / game-over checks
    └── Restart flow
```

## Code Walkthrough

### Constants

At the top of the script, configuration values define the look and feel:

- **`GRID_SIZE`** — 4×4 board
- **`CELL_SIZE`** / **`PADDING`** — pixel dimensions for each tile on the canvas
- **`TILE_COLORS`** / **`TEXT_COLORS`** — hex colors matching the original 2048 palette
- **`BACKGROUND_COLOR`** / **`EMPTY_CELL_COLOR`** — board and empty-cell styling

### `Game2048.__init__`

The constructor sets up the Tkinter window:

1. Creates a **score label** at the top.
2. Creates a **canvas** sized to fit the full grid.
3. Initializes `self.board` as a 4×4 list of zeros (empty cells).
4. Spawns two starting tiles via `add_new_tile()`.
5. Draws the initial board and binds keyboard input with `root.bind("<Key>", self.handle_key)`.

### Board representation

The game state is stored in `self.board`, a 2D list where each cell holds an integer tile value or `0` for empty.

### Adding tiles — `add_new_tile()`

Finds all empty cells `(row, col)` where the value is `0`, picks one at random, and assigns either **2** (90%) or **4** (10%).

### Rendering — `draw_board()`

Clears the canvas and redraws every cell:

- Empty cells use `EMPTY_CELL_COLOR`.
- Filled cells use colors from `TILE_COLORS` (defaulting to dark gray for values above 2048).
- Tile numbers are centered in each cell with bold Helvetica text.

The score label is updated after each redraw.

### Movement logic

All four directions reuse the same core row operations:

| Method | Role |
|--------|------|
| `compress(row)` | Slides non-zero values to the left, padding with zeros |
| `merge(row)` | Combines adjacent equal values (left to right), doubles the left tile, clears the right, and adds the new value to the score |
| `move_left()` | For each row: compress → merge → compress; returns `True` if anything changed |

Other directions are derived without duplicating merge logic:

- **`move_right()`** — reverse each row, move left, reverse again
- **`move_up()`** — transpose the board, move left, transpose back
- **`move_down()`** — transpose, move right, transpose back

This keeps merge behavior consistent in every direction.

### Input handling — `handle_key()`

Maps arrow keys to the corresponding move method. If the board changed:

1. A new tile is added.
2. The board is redrawn.
3. Win and game-over conditions are checked.

### Win and game over

- **`check_win()`** — returns `True` if any cell equals **2048**.
- **`check_game_over()`** — returns `True` when there are no empty cells and no horizontal or vertical pairs that can merge.

### Restart — `restart()` and `show_message()`

`show_message()` opens a popup with the result and a **Play Again** button. Clicking it closes the popup and calls `restart()`, which resets the score, clears the board, spawns two new tiles, and redraws.

### Entry point

```python
if __name__ == "__main__":
    root = tk.Tk()
    game = Game2048(root)
    root.mainloop()
```

Creates the Tk root window, instantiates the game, and starts the event loop.

## License

No license file is included. Add one if you plan to distribute this project.
