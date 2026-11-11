import tkinter as tk
from config import BG, FG, FONT
from pages.base_page import BasePage

class SelectionPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(
            self,
            text = "Media and Entertainment",
            font=(FONT, 34),
            fg=FG,
            bg=BG,
            justify="center"
        ).pack(pady=45 )

        tk.Label(
            self,
            text ="What do you want?",
            font=(FONT, 22),
            fg=FG,
            bg=BG,
            justify="center"
        ).pack()

        tk.Button(
            self,
            text = "Watch Movies",
            font=(FONT, 20),
            fg=FG,
            bg=BG,
            activebackground=BG,
            activeforeground="#aaaaaa",
            highlightthickness=0,
            cursor="hand2",
            command=self.go_movies
        ).pack(pady=10)

        tk.Button(
            self,
            text="Listen to music",
            font=(FONT, 20),
            fg=FG,
            bg=BG,
            activebackground=BG,
            activeforeground="#aaaaaa",
            highlightthickness=0,
            cursor="hand2",
            command=self.go_music
        ).pack(pady=10)

        tk.Button(
            self,
            text="Play a game",
            font=(FONT, 20),
            fg=FG,
            bg=BG,
            activebackground=BG,
            activeforeground="#aaaaaa",
            highlightthickness=0,
            cursor="hand2",
            command=self.go_games
        ).pack(pady=10)


    def go_movies(self):
        self.controller.show_page("movies")
    def go_music(self):
        self.controller.show_page("music")
    def go_games(self):
        self.controller.show_page("games")
