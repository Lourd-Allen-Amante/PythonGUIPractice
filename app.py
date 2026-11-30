import tkinter as tk
from config import BG
from pages.login_page import LoginPage
from pages.selection_page import SelectionPage
from pages.movies_page import MoviesPage
from pages.music_page import MusicPage
from pages.register_page import RegisterPage
from services.db import create_users_table
from pages.movie_description import MovieDescriptionPage
from pages.movie_player import MoviePlayerPage
from pages.game_page import GamePage


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Media and Entertainment")
        self.geometry("1090x760")
        self.resizable(width=False, height=False)
        self.configure(bg=BG)

        self.container = tk.Frame(self, bg=BG)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        create_users_table()

        self.pages =  {}

        self.selected_item = None
        self.add_page("login", LoginPage)
        self.add_page("selection", SelectionPage)
        self.add_page("movies", MoviesPage)
        self.add_page("movie_description", MovieDescriptionPage)
        self.add_page("movie_player", MoviePlayerPage)
        self.add_page("music", MusicPage)
        self.add_page("games", GamePage)
        self.add_page("register", RegisterPage)

        self.show_page("login")

    def add_page(self, name, page_class):
        page = page_class(self.container, self)
        page.grid(row=0, column=0, sticky="nsew")
        self.pages[name] = page

    def show_page(self, name):
        if name in self.pages:
            page = self.pages[name]
            page.tkraise()
            if hasattr(page, "on_show"):
                page.on_show()
        else:
            print("There is no page about",name)



