"""
Tic-Tac-Toe -- 2 Player or vs Unbeatable AI (Minimax Algorithm)
------------------------------------------------------------------
Modes:
  1) 2 Players      -> Player 1 = X, Player 2 = O, take turns on the
                        same computer.
  2) Player vs AI    -> You = X, AI = O. The AI uses minimax, so it
                        explores every possible future game state and
                        always plays optimally -- it can never lose,
                        only win or draw.
Made by: Yashraj Yadav for SIP review 2026
"""

import tkinter as tk
from tkinter import messagebox

X = "X"
O = "O"
EMPTY = ""

WIN_COMBOS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]

#colors for the Ui (used claude's code as reference for color palette)
BG = "#1e1e2e"
SURFACE = "#282838"
ACCENT = "#89b4fa"       # X color
ACCENT2 = "#f38ba8"      # O color
WIN_COLOR = "#a6e3a1"
TEXT = "#cdd6f4"
MUTED = "#6c7086"
CELL_IDLE = "#313244"
CELL_HOVER = "#3a3a52"


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.root.resizable(True, True)
        self.root.configure(bg=BG)

        self.mode = None          # "2P" or "AI"
        self.board = [EMPTY] * 9
        self.buttons = []
        self.current_player = X
        self.game_over = False

        self.build_mode_screen()
        self.center_window()

    def center_window(self):
        self.root.update_idletasks()
        w = self.root.winfo_reqwidth()
        h = self.root.winfo_reqheight()

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        # Leave room for taskbars / title bars so the window never
        # ends up taller than the visible screen area.
        max_h = int(screen_h * 0.85)
        max_w = int(screen_w * 0.9)
        w = min(w, max_w)
        h = min(h, max_h)

        x = (screen_w // 2) - (w // 2)
        y = (screen_h // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")
        self.root.minsize(w, h)

#mode selection screen

    def build_mode_screen(self):
        self.mode_frame = tk.Frame(self.root, bg=BG, padx=40, pady=40)
        self.mode_frame.grid(row=0, column=0)

        tk.Label(
            self.mode_frame,
            text="TIC · TAC · TOE",
            font=("Segoe UI", 24, "bold"),
            fg=ACCENT,
            bg=BG,
        ).pack(pady=(0, 6))

        tk.Label(
            self.mode_frame,
            text="choose a mode to begin",
            font=("Segoe UI", 10),
            fg=MUTED,
            bg=BG,
        ).pack(pady=(0, 24))

        self.make_menu_button(
            self.mode_frame, "👤  2 Players", lambda: self.start_game("2P")
        ).pack(pady=6)

        self.make_menu_button(
            self.mode_frame, "🤖  Player vs AI", lambda: self.start_game("AI")
        ).pack(pady=6)

    def make_menu_button(self, parent, text, command):
        btn = tk.Button(
            parent,
            text=text,
            font=("Segoe UI", 13),
            fg=TEXT,
            bg=SURFACE,
            activebackground=CELL_HOVER,
            activeforeground=TEXT,
            relief="flat",
            width=20,
            pady=10,
            bd=0,
            cursor="hand2",
            command=command,
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=CELL_HOVER))
        btn.bind("<Leave>", lambda e: btn.config(bg=SURFACE))
        return btn

    def start_game(self, mode):
        self.mode = mode
        self.mode_frame.destroy()
        self.build_board_screen()
        self.center_window()

#ui screen for the game board (used claude's code as reference for UI design)

    def build_board_screen(self):
        outer = tk.Frame(self.root, bg=BG, padx=16, pady=14)
        outer.grid(row=0, column=0)

        tk.Label(
            outer,
            text="TIC · TAC · TOE",
            font=("Segoe UI", 14, "bold"),
            fg=ACCENT,
            bg=BG,
        ).pack(pady=(0, 4))

        label_text = "Player 1's turn (X)" if self.mode == "2P" else "Your turn (X)"
        self.status_label = tk.Label(
            outer, text=label_text, font=("Segoe UI", 12), fg=TEXT, bg=BG, pady=8
        )
        self.status_label.pack()

        board_frame = tk.Frame(outer, bg=BG)
        board_frame.pack(pady=10)

        for i in range(9):
            cell_wrap = tk.Frame(board_frame, bg=BG)
            cell_wrap.grid(
                row=i // 3, column=i % 3, padx=4, pady=4
            )
            btn = tk.Button(
                cell_wrap,
                text=EMPTY,
                font=("Segoe UI", 24, "bold"),
                width=3,
                height=1,
                fg=TEXT,
                bg=CELL_IDLE,
                activebackground=CELL_HOVER,
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda idx=i: self.cell_clicked(idx),
            )
            btn.pack()
            btn.bind("<Enter>", lambda e, b=btn, idx=i: self.on_hover(b, idx, True))
            btn.bind("<Leave>", lambda e, b=btn, idx=i: self.on_hover(b, idx, False))
            self.buttons.append(btn)

        btn_frame = tk.Frame(outer, bg=BG)
        btn_frame.pack(pady=(12, 0))

        self.make_small_button(btn_frame, "↻ Restart", self.restart).pack(
            side="left", padx=5
        )
        self.make_small_button(btn_frame, "⇤ Change Mode", self.change_mode).pack(
            side="left", padx=5
        )

    def make_small_button(self, parent, text, command):
        btn = tk.Button(
            parent,
            text=text,
            font=("Segoe UI", 10),
            fg=TEXT,
            bg=SURFACE,
            activebackground=CELL_HOVER,
            activeforeground=TEXT,
            relief="flat",
            bd=0,
            padx=10,
            pady=6,
            cursor="hand2",
            command=command,
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=CELL_HOVER))
        btn.bind("<Leave>", lambda e: btn.config(bg=SURFACE))
        return btn

    def on_hover(self, btn, idx, entering):
        if self.board[idx] != EMPTY or self.game_over:
            return
        btn.config(bg=CELL_HOVER if entering else CELL_IDLE)

#game logic

    def cell_clicked(self, idx):
        if self.game_over or self.board[idx] != EMPTY:
            return

        if self.mode == "AI" and self.current_player == O:
            return

        self.place_mark(idx, self.current_player)

        if self.check_end_and_report():
            return

        self.switch_turn()

        if self.mode == "AI" and self.current_player == O and not self.game_over:
            self.status_label.config(text="AI is thinking...")
            self.root.after(300, self.ai_move)

    def ai_move(self):
        if self.game_over:
            return

        best_score = -float("inf")
        best_idx = None

        for i in range(9):
            if self.board[i] == EMPTY:
                self.board[i] = O
                score = self.minimax(depth=0, is_maximizing=False)
                self.board[i] = EMPTY
                if score > best_score:
                    best_score = score
                    best_idx = i

        self.place_mark(best_idx, O)

        if self.check_end_and_report():
            return

        self.switch_turn()

    def place_mark(self, idx, player):
        self.board[idx] = player
        color = ACCENT if player == X else ACCENT2
        self.buttons[idx].config(text=player, fg=color, bg=CELL_IDLE)

    def switch_turn(self):
        self.current_player = O if self.current_player == X else X
        if self.mode == "2P":
            who = "Player 1's turn (X)" if self.current_player == X else "Player 2's turn (O)"
            self.status_label.config(text=who)
        else:
            self.status_label.config(
                text="Your turn (X)" if self.current_player == X else "AI is thinking..."
            )

#Ai part for unbeatable AI using minimax algorithm

    def minimax(self, depth, is_maximizing):
        winner = self.get_winner()
        if winner == O:
            return 10 - depth
        if winner == X:
            return depth - 10
        if self.is_board_full():
            return 0

        if is_maximizing:
            best = -float("inf")
            for i in range(9):
                if self.board[i] == EMPTY:
                    self.board[i] = O
                    best = max(best, self.minimax(depth + 1, False))
                    self.board[i] = EMPTY
            return best
        else:
            best = float("inf")
            for i in range(9):
                if self.board[i] == EMPTY:
                    self.board[i] = X
                    best = min(best, self.minimax(depth + 1, True))
                    self.board[i] = EMPTY
            return best

    def get_winner(self):
        for a, b, c in WIN_COMBOS:
            if self.board[a] != EMPTY and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a]
        return None

    def is_board_full(self):
        return EMPTY not in self.board

    def check_end_and_report(self):
        winner = self.get_winner()
        if winner:
            self.game_over = True
            self.highlight_winning_line()
            if self.mode == "2P":
                msg = f"Player {'1' if winner == X else '2'} ({winner}) wins! 🎉"
            else:
                msg = "You win! 🎉" if winner == X else "AI wins. Better luck next time!"
            self.status_label.config(text=msg)
            self.root.after(150, lambda: messagebox.showinfo("Game Over", msg))
            return True

        if self.is_board_full():
            self.game_over = True
            self.status_label.config(text="It's a draw!")
            self.root.after(150, lambda: messagebox.showinfo("Game Over", "It's a draw!"))
            return True

        return False

    def highlight_winning_line(self):
        for a, b, c in WIN_COMBOS:
            if self.board[a] != EMPTY and self.board[a] == self.board[b] == self.board[c]:
                for idx in (a, b, c):
                    self.buttons[idx].config(bg=WIN_COLOR, fg="#1e1e2e")
                return

    def restart(self):
        self.board = [EMPTY] * 9
        self.current_player = X
        self.game_over = False
        for btn in self.buttons:
            btn.config(text=EMPTY, bg=CELL_IDLE, fg=TEXT)
        if self.mode == "2P":
            self.status_label.config(text="Player 1's turn (X)")
        else:
            self.status_label.config(text="Your turn (X)")

    def change_mode(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.board = [EMPTY] * 9
        self.buttons = []
        self.current_player = X
        self.game_over = False
        self.build_mode_screen()
        self.center_window()


if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
