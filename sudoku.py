import random
import copy
from typing import List, Tuple, Optional

Grid = List[List[int]]

def print_grid(grid: Grid):
    """Nicely print a 9x9 Sudoku grid (0 means empty)."""
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("-" * 21)
        row = ""
        for c in range(9):
            if c % 3 == 0 and c != 0:
                row += "| "
            val = grid[r][c]
            row += (str(val) if val != 0 else ".") + " "
        print(row)
    print()

def valid_candidates(grid: Grid, row: int, col: int) -> List[int]:
    """Return a list of valid candidates for grid[row][col]."""
    if grid[row][col] != 0:
        return []
    present = set()
    present.update(grid[row])                          # row
    present.update(grid[r][col] for r in range(9))     # column
    br, bc = 3 * (row // 3), 3 * (col // 3)            # block
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            present.add(grid[r][c])
    return [n for n in range(1, 10) if n not in present]

def solve_backtrack(grid: Grid, limit_solutions: int = 2) -> int:
    """
    Backtracking solver. Counts solutions up to limit_solutions and returns the count.
    Uses MRV (choose cell with fewest candidates) to speed up.
    """
    empties = [(r, c) for r in range(9) for c in range(9) if grid[r][c] == 0]
    if not empties:
        return 1
    # MRV heuristic
    best_cell = None
    best_cands = None
    for (r, c) in empties:
        cands = valid_candidates(grid, r, c)
        if best_cands is None or len(cands) < len(best_cands):
            best_cands = cands
            best_cell = (r, c)
        if len(best_cands) == 0:
            break
    if not best_cands:
        return 0
    r, c = best_cell
    total = 0
    for val in best_cands:
        grid[r][c] = val
        total += solve_backtrack(grid, limit_solutions - total if limit_solutions > total else 0)
        grid[r][c] = 0
        if total >= limit_solutions:
            break
    return total

def generate_full_solution() -> Grid:
    """Generate a complete solved Sudoku grid via randomized backtracking."""
    grid = [[0]*9 for _ in range(9)]
    # Fill diagonal 3x3 blocks randomly (speeds generation & helps validity)
    for k in range(3):
        nums = list(range(1, 10))
        random.shuffle(nums)
        br, bc = 3*k, 3*k
        for i in range(3):
            for j in range(3):
                grid[br+i][bc+j] = nums.pop()
    # Backtracking fill remaining cells; shuffle candidates for randomness
    def fill_cell(index=0) -> bool:
        if index >= 81:
            return True
        r, c = divmod(index, 9)
        if grid[r][c] != 0:
            return fill_cell(index + 1)
        cands = valid_candidates(grid, r, c)
        random.shuffle(cands)
        for val in cands:
            grid[r][c] = val
            if fill_cell(index + 1):
                return True
            grid[r][c] = 0
        return False
    fill_cell(0)
    return grid

def make_puzzle(full_grid: Grid, removals: int = 40, ensure_unique: bool = True) -> Grid:
    """
    Remove `removals` numbers from `full_grid` to create a puzzle.
    If ensure_unique=True, only accept removals that keep the puzzle uniquely solvable.
    """
    puzzle = copy.deepcopy(full_grid)
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    removed = 0
    for (r, c) in cells:
        if removed >= removals:
            break
        if puzzle[r][c] == 0:
            continue
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        if ensure_unique:
            # check uniqueness by counting solutions up to 2
            grid_copy = copy.deepcopy(puzzle)
            sols = solve_backtrack(grid_copy, limit_solutions=2)
            if sols != 1:  # if 0 or >1, revert
                puzzle[r][c] = backup
                continue
        removed += 1
    return puzzle

# ---- Example usage ----
if __name__ == "__main__":
    random.seed(1)  # comment out for non-deterministic puzzles
    full = generate_full_solution()
    puzzle = make_puzzle(full, removals=40, ensure_unique=True)
    print("Generated full solution:")
    print_grid(full)
    print("Puzzle (zeros as .):")
    print_grid(puzzle)
    print("Sanity check - number of solutions found (up to 2):",
          solve_backtrack(copy.deepcopy(puzzle), limit_solutions=2))
