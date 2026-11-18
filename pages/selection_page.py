import tkinter as tk
from config import IMG_DIR, BG, FG, FONT
from pages.base_page import BasePage

class SelectionPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file=str(IMG_DIR / "selectionPage.png"))

        self.canvas = tk.Canvas(
            self,
            width = 1090,
            height = 760,
            highlightthickness=0,
        )
        self.canvas.pack(
            fill="both",
            expand=True
        )

        self.canvas.create_image(
            0, 0,
            image = self.bg_image,
            anchor="nw"
        )

        self.canvas.create_text(
            545,121,
            text = "Media and Entertainment",
            font = (FONT, 36, "bold"),
            fill = FG,
            justify="center"
        )

        self.canvas.create_text(
            545,236,
            text = "What do you want?",
            font = (FONT, 22),
            fill = FG,
            justify="center"
        )

        self.canvas.create_text(
            545, 307,
            text = "Watch Movies",
            font = (FONT, 16, "underline"),
            fill = FG,
            justify = "center",
            tags = "movies_link"
        )
        self.canvas.tag_bind(
            "movies_link",
            "<Button-1>",
            self.goTo("movies")
        )
        self.canvas.tag_bind(
            "movies_link",
            "<Enter>",
            self.onEnter
        )
        self.canvas.tag_bind(
            "movies_link",
            "<Leave>",
            self.onExit
        )

        self.canvas.create_text(
            545, 359,
            text = "Listen to Music",
            font = (FONT, 16, "underline"),
            fill = FG,
            justify = "center",
            tags = "music_link"
        )
        self.canvas.tag_bind(
            "music_link",
            "<Button-1>",
            self.goTo("music")
        )
        self.canvas.tag_bind(
            "music_link",
            "<Enter>",
            self.onEnter
        )
        self.canvas.tag_bind(
            "music_link",
            "<Leave>",
            self.onExit
        )

        self.canvas.create_text(
            545, 415,
            text = "Play a game",
            font = (FONT, 16, "underline"),
            fill = FG,
            justify = "center",
            tags = "games_link"
        )
        self.canvas.tag_bind(
            "games_link",
            "<Button-1>",
            self.goTo("games")
        )
        self.canvas.tag_bind(
            "games_link",
            "<Enter>",
            self.onEnter
        )
        self.canvas.tag_bind(
            "games_link",
            "<Leave>",
            self.onExit
        )

        self.canvas.create_text(
            15, 17,
            text="Log out",
            font=(FONT, 16, "underline"),
            fill=FG,
            justify="center",
            anchor="nw",
            tags="logout_link"
        )
        self.canvas.tag_bind(
            "logout_link",
            "<Button-1>",
            self.goTo("login")
        )
        self.canvas.tag_bind(
            "logout_link",
            "<Enter>",
            self.onEnter
        )
        self.canvas.tag_bind(
            "logout_link",
            "<Leave>",
            self.onExit
        )

    def goTo(self, desti):
        def command(event):
            self.controller.show_page(desti)
        return command
    def onEnter(self, event):
        self.canvas.config(cursor="hand2")
    def onExit(self, event):
        self.canvas.config(cursor="")






