import tkinter as tk
from config import BG, FG, FONT
from pages.base_page import BasePage


class MoviesPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(
            self,
            text = "Movies",
            font =(FONT, 24, "bold"),
            fg= FG, bg= BG
        ).pack(pady=(30, 10))

        tk.Button(
            self,
            text= "Back",
            font=(FONT, 10),
            fg=FG, bg=BG, activebackground=BG, activeforeground="#aaaaaa",
            highlightthickness=0,
            cursor="hand2",
            command=self.go_back
        ).pack()

    def go_back(self):
        self.controller.show_page("selection")