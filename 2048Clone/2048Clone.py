import tkinter as tk
import random

GRID_SIZE = 4
CELL_SIZE = 100
PADDING = 10

BACKGROUND_COLOR = "#bbada0"
EMPTY_CELL_COLOR = "#cdc1b4"

TILE_COLORS = {
    2: "#eee4da",
    4: "#ede0c8",
    8: "#f2b179",
    16: "#f59563",
    32: "#f67c5f",
    64: "#f65e3b",
    128: "#edcf72",
    256: "#edcc61",
    512: "#edc850",
    1024: "#edc53f",
    2048: "#edc22e",
}

TEXT_COLORS = {
    2: "#776e65",
    4: "#776e65",
}

FONT = ("Helvetica", 24, "bold")


class Game2048:
    def __init__(self, root):
        self.root = root
        self.root.title("2048")

        self.score = 0

        self.score_label = tk.Label(
            root, text="Score: 0", font=("Helvetica", 16, "bold")
        )
        self.score_label.pack(pady=5)

        self.canvas = tk.Canvas(
            root,
            width=GRID_SIZE * CELL_SIZE,
            height=GRID_SIZE * CELL_SIZE,
            bg=BACKGROUND_COLOR,
            highlightthickness=0
        )
        self.canvas.pack()

        self.board = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]

        self.add_new_tile()
        self.add_new_tile()

        self.draw_board()

        root.bind("<Key>", self.handle_key)

    def add_new_tile(self):
        empty_cells = [
            (r, c)
            for r in range(GRID_SIZE)
            for c in range(GRID_SIZE)
            if self.board[r][c] == 0
        ]

        if empty_cells:
            r, c = random.choice(empty_cells)
            self.board[r][c] = 2 if random.random() < 0.9 else 4

    def draw_board(self):
        self.canvas.delete("all")

        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                x1 = col * CELL_SIZE + PADDING
                y1 = row * CELL_SIZE + PADDING
                x2 = x1 + CELL_SIZE - 2 * PADDING
                y2 = y1 + CELL_SIZE - 2 * PADDING

                value = self.board[row][col]

                color = TILE_COLORS.get(value, "#3c3a32") if value else EMPTY_CELL_COLOR

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color,
                    outline=""
                )

                if value:
                    text_color = TEXT_COLORS.get(value, "#f9f6f2")
                    self.canvas.create_text(
                        (x1 + x2) // 2,
                        (y1 + y2) // 2,
                        text=str(value),
                        font=FONT,
                        fill=text_color
                    )

        self.score_label.config(text=f"Score: {self.score}")

    def compress(self, row):
        new_row = [num for num in row if num != 0]
        new_row += [0] * (GRID_SIZE - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(GRID_SIZE - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return row

    def move_left(self):
        moved = False

        for r in range(GRID_SIZE):
            original = self.board[r][:]

            row = self.compress(self.board[r])
            row = self.merge(row)
            row = self.compress(row)

            self.board[r] = row

            if original != row:
                moved = True

        return moved

    def reverse(self):
        self.board = [row[::-1] for row in self.board]

    def transpose(self):
        self.board = [list(row) for row in zip(*self.board)]

    def move_right(self):
        self.reverse()
        moved = self.move_left()
        self.reverse()
        return moved

    def move_up(self):
        self.transpose()
        moved = self.move_left()
        self.transpose()
        return moved

    def move_down(self):
        self.transpose()
        moved = self.move_right()
        self.transpose()
        return moved

    def handle_key(self, event):
        moved = False

        if event.keysym == "Left":
            moved = self.move_left()
        elif event.keysym == "Right":
            moved = self.move_right()
        elif event.keysym == "Up":
            moved = self.move_up()
        elif event.keysym == "Down":
            moved = self.move_down()

        if moved:
            self.add_new_tile()
            self.draw_board()

            if self.check_win():
                self.show_message("You Win!")

            elif self.check_game_over():
                self.show_message("Game Over!")

    def check_win(self):
        return any(
            self.board[r][c] == 2048
            for r in range(GRID_SIZE)
            for c in range(GRID_SIZE)
        )

    def check_game_over(self):
        # Empty cell exists
        for row in self.board:
            if 0 in row:
                return False

        # Horizontal check
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE - 1):
                if self.board[r][c] == self.board[r][c + 1]:
                    return False

        # Vertical check
        for r in range(GRID_SIZE - 1):
            for c in range(GRID_SIZE):
                if self.board[r][c] == self.board[r + 1][c]:
                    return False

        return True

    def show_message(self, message):
        popup = tk.Toplevel(self.root)
        popup.title(message)

        tk.Label(
            popup,
            text=message,
            font=("Helvetica", 24, "bold")
        ).pack(padx=30, pady=20)

        tk.Button(
            popup,
            text="Play Again",
            command=lambda: [popup.destroy(), self.restart()]
        ).pack(pady=10)

    def restart(self):
        self.score = 0
        self.board = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.add_new_tile()
        self.add_new_tile()
        self.draw_board()


if __name__ == "__main__":
    root = tk.Tk()
    game = Game2048(root)
    root.mainloop()
