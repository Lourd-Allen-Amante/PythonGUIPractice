import tkinter as tk
from config import BG, FG, FONT, IMG_DIR
from pages.base_page import BasePage


class MusicPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file=str(IMG_DIR / "musicPage.png"))
        self.play_img = tk.PhotoImage(file=str(IMG_DIR / "play.png"))
        self.pause_img = tk.PhotoImage(file=str(IMG_DIR / "pause.png"))
        self.prev_img = tk.PhotoImage(file=str(IMG_DIR / "prev.png"))
        self.next_img = tk.PhotoImage(file=str(IMG_DIR / "next.png"))
        self.bar_img = tk.PhotoImage(file=str(IMG_DIR / "timestamp.png"))

        self.playing = False

        self.canvas = tk.Canvas(
            self,
            width = 1090,
            height = 760,
            highlightthickness = 0,
        )

        self.canvas.pack(
            fill = "both",
            expand = True,
        )

        self.canvas.create_image(
            0,
            0,
            image = self.bg_image,
            anchor = "nw"
        )

        self.canvas.create_text(
            15, 17,
            text = "Go \nback?",
            font = (FONT, 11, "bold", "underline"),
            fill = FG,
            anchor = "nw",
            tags = "back_link"
        )

        self.canvas.tag_bind(
            "back_link",
            "<Button-1>",
            lambda event: self.controller.show_page("selection")
        )
        self.canvas.tag_bind(
            "back_link",
            "<Enter>",
            lambda event: self.canvas.config(cursor="hand2")
        )
        self.canvas.tag_bind(
            "back_link",
            "<Leave>",
            lambda event: self.canvas.config(cursor="")
        )

        self.canvas.create_text(
            127 , 42,
            text = "Playlist",
            font = (FONT, 20, "bold"),
            fill = FG,
            anchor = "w",
        )

        headers = [("#", 28), ("Music Title", 252), ("Duration", 439), ("Album", 595)]

        for text, x in headers:
            self.canvas.create_text(
                x, 89,
                text = text,
                font = (FONT, 11, "bold"),
                fill = FG,
                anchor = "w",
            )
        self.songs = [
            ("Dummy Song 1", "3:45", "Album One"),
            ("Dummy Song 2", "4:02", "Album Two"),
        ]

        for i, song in enumerate(self.songs):
            y = 154 + i * 89
            title, duration, album = song

            self.canvas.create_text(
                28, y,
                text=str(i + 1),
                font=(FONT, 11),
                fill = FG,
                anchor = "w",
            )

            self.canvas.create_rectangle(
                108, y - 25, 158, y + 25,
                fill = "#d9d9d9",
                outline = ""
            )

            self.canvas.create_text(
                252, y,
                text = title,
                font = (FONT, 11),
                fill = FG,
                anchor = "w",
            )
            self.canvas.create_text(
                439, y,
                text = duration,
                font = (FONT, 11),
                fill = FG,
                anchor = "w",
            )
            self.canvas.create_text(
                595, y,
                text = album,
                font = (FONT, 11),
                fill = FG,
                anchor = "w",
            )
            self.panel_cover = self.canvas.create_rectangle(
                775, 111, 1067, 371,
                fill = "#d9d9d9",
                outline = ""
            )

            self.panel_title = self.canvas.create_text(
                781, 418,
                text = "Music Title",
                font = (FONT, 16, "bold"),
                fill = FG,
                anchor = "w",
                width = 290
            )

            self.panel_artist = self.canvas.create_text(
                781, 450,
                text = "Artist",
                font = (FONT, 11),
                fill = FG,
                anchor = "w",
                width = 290
            )

            self.canvas.create_image(
                156, 724,
                image = self.play_img,
                tags = "play_btn"
            )
            self.canvas.create_image(
                207, 724,
                image = self.prev_img,
                tags = "prev_btn"
            )
            self.canvas.create_image(
                243, 724,
                image = self.next_img,
                tags = "next_btn"
            )

            self.make_clickable(
                "play_btn",
                self.toggle_play
            )
            self.make_clickable(
                "prev_btn",
                lambda: print("prev")
            )
            self.make_clickable(
                "next_btn",
                lambda: print("next")
            )

    def make_clickable(self, tag, command):
        self.canvas.tag_bind(
            tag,
            "<Button-1>",
            lambda event: command()
        )
        self.canvas.tag_bind(
            tag,
            "<Enter>",
            lambda event: self.canvas.config(cursor="hand2")
        )
        self.canvas.tag_bind(
            tag,
            "<Leave>",
            lambda event: self.canvas.config(cursor="")
        )
    def toggle_play(self):
        if self.playing == False:
            print("play")
            self.playing = True
            self.canvas.itemconfig("play_btn", image=self.pause_img)
        else:
            print("paused")
            self.playing = False
            self.canvas.itemconfig("play_btn", image=self.play_img)




