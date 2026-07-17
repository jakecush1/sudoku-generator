import tkinter as tk
from tkinter import messagebox
import random, copy

# ==== Sudoku generation ====
def valid(board, r, c, val):
    if val in board[r]: return False
    if val in [board[i][c] for i in range(9)]: return False
    br, bc = 3*(r//3), 3*(c//3)
    for i in range(br, br+3):
        for j in range(bc, bc+3):
            if board[i][j] == val:
                return False
    return True

def solve(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                nums = list(range(1,10))
                random.shuffle(nums)
                for val in nums:
                    if valid(board,r,c,val):
                        board[r][c] = val
                        if solve(board): return True
                        board[r][c] = 0
                return False
    return True

def generate_full():
    board = [[0]*9 for _ in range(9)]
    solve(board)
    return board

def make_puzzle(board, removals=45):
    puzzle = copy.deepcopy(board)
    cells = [(r,c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    for i in range(removals):
        r,c = cells[i]
        puzzle[r][c] = 0
    return puzzle

# ==== GUI ====
class SudokuGUI:
    def __init__(self, master):
        self.master = master
        master.title("Sudoku")

        full = generate_full()
        self.solution = copy.deepcopy(full)
        self.puzzle = make_puzzle(full, removals=45)

        self.entries = [[None for _ in range(9)] for _ in range(9)]

        # main frame uses grid for everything
        self.main_frame = tk.Frame(master, padx=10, pady=10)
        self.main_frame.grid(row=0, column=0)

        # Sudoku cells
        for r in range(9):
            for c in range(9):
                e = tk.Entry(self.main_frame, width=2, font=("Arial", 20), justify="center",
                             bd=2, relief="ridge")
                e.grid(row=r, column=c, padx=(0 if c%3 else 3), pady=(0 if r%3 else 3))
                if self.puzzle[r][c] != 0:
                    e.insert(0, str(self.puzzle[r][c]))
                    e.config(state="disabled", disabledforeground="black")
                self.entries[r][c] = e

        # Buttons under the grid
        self.check_btn = tk.Button(master, text="Check Solution", command=self.check_solution)
        self.check_btn.grid(row=1, column=0, pady=5)

        self.reset_btn = tk.Button(master, text="Reset Puzzle", command=self.reset_puzzle)
        self.reset_btn.grid(row=2, column=0, pady=5)

    def check_solution(self):
        grid = [[0]*9 for _ in range(9)]
        for r in range(9):
            for c in range(9):
                val = self.entries[r][c].get()
                if val.isdigit():
                    grid[r][c] = int(val)
        if grid == self.solution:
            messagebox.showinfo("Sudoku", "🎉 Congratulations, you solved it!")
        else:
            messagebox.showwarning("Sudoku", "❌ Not correct yet, keep trying!")

    def reset_puzzle(self):
        for r in range(9):
            for c in range(9):
                if self.puzzle[r][c] == 0:
                    self.entries[r][c].delete(0, tk.END)

# ==== Run ====
if __name__ == "__main__":
    root = tk.Tk()
    SudokuGUI(root)
    root.mainloop()
