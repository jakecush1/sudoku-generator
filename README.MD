# sudoku-generator

**Play the browser game:** [jakecushway.ca/sudoku](https://www.jakecushway.ca/sudoku)

Three self-contained Sudoku generators — a command-line version, a desktop GUI, and a browser game. Each file runs on its own; there's no shared package or build step.

All three build puzzles the same way: generate a complete, valid solution with randomized backtracking, then strip cells back out. Two of them verify that what's left still has exactly one solution.

## Files

| File | What it is | Run it with |
| --- | --- | --- |
| `sudoku.py` | CLI generator. Prints a full solution and a puzzle. | `python3 sudoku.py` |
| `sudoku2.py` | Playable Tkinter desktop app. | `python3 sudoku2.py` |
| `sudokuJs.html` | Playable browser game, vanilla JS, no dependencies. | Open in a browser |

## `sudoku.py`

Pure standard library. Generates a solved grid by filling the three diagonal 3×3 blocks with shuffled digits and backtracking through the rest, then removes cells one at a time — reverting any removal that would leave the puzzle with zero or multiple solutions.

Key functions:

- `generate_full_solution()` → a complete valid grid
- `make_puzzle(full_grid, removals=40, ensure_unique=True)` → a puzzle grid, `0` for blanks
- `solve_backtrack(grid, limit_solutions=2)` → solution count, capped at the limit
- `print_grid(grid)` → prints with box separators, blanks shown as `.`

The solver uses an MRV heuristic (always expand the cell with the fewest candidates), and the solution counter stops at 2 since "more than one" is all uniqueness checking needs to know.

Note that `random.seed(1)` is set in `__main__`, so it produces the same puzzle every run. Comment it out for random puzzles.

## `sudoku2.py`

A Tkinter grid of `Entry` widgets. Clues are pre-filled and disabled; you type into the blanks.

- **Check Solution** — compares your entries against the stored solution
- **Reset Puzzle** — clears everything you typed, keeps the clues

Removes 45 cells at random. Unlike `sudoku.py`, it doesn't verify uniqueness, so a generated puzzle may have more than one valid answer.

## `sudokuJs.html`

Single file — markup, styles, and the full engine inline. Open it directly; no server needed.

- Three difficulty levels (36 / 32 / 28 clues) with unique-solution enforcement
- Pencil-mark notes (space bar or the checkbox toggles the mode)
- Hint, Solve, Check, and Clear Notes
- Keyboard input: arrows to move, 1–9 to place, Backspace/Delete to erase
- Number pad for mouse/touch, plus row/column/box highlighting on the selected cell
- Wrong entries are flagged live against the solution

Generation runs on the main thread, so the hardest setting can take a second or two.

## Requirements

- **Python files:** Python 3.x, standard library only. `sudoku2.py` needs Tkinter — bundled with most Python installs; on Debian/Ubuntu it's `sudo apt install python3-tk`.
- **HTML file:** any modern browser.

## License

MIT
