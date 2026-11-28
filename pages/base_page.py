import tkinter as tk
from config import BG

class BasePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller

    def on_show(self):
        pass