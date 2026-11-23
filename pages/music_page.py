import tkinter as tk
from config import BG, FG, FONT, IMG_DIR
from pages.base_page import BasePage
from services.jamendo import get_clean_tracks

def short_text(text, max_len):
    text = str(text)
    if len(text) > max_len:
        return text[: max_len - 3] + "..."
    return text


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
        self.current_index = 0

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
        self.search_entry = tk.Entry(
            self,
            font = (FONT, 12),
            bg = "#777777",
            fg = FG,
            insertbackground=FG,
            bd = 0,
            highlightthickness=0
        )
        self.search_entry.place(
            x=270, y=32,
            width=450,
            height=29
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_songs()
        )

        self.songs = []


        self.panel_cover = self.canvas.create_rectangle(
            775, 111, 1067, 371,
            fill = "#d9d9d9",
            outline = ""
        )

        self.panel_title = self.canvas.create_text(
            781, 418,
            text = "",
            font = (FONT, 16, "bold"),
            fill = FG,
            anchor = "w",
            width = 290
        )

        self.panel_artist = self.canvas.create_text(
            781, 450,
            text = "",
            font = (FONT, 11),
            fill = FG,
            anchor = "w",
            width = 290
        )

        self.bar_cover = self.canvas.create_rectangle(
            20, 671, 111, 752,
            fill =  "#d9d9d9",
            outline = ""
        )

        self.bar_title = self.canvas.create_text(
            137, 657,
            text = "",
            font = (FONT, 14, "bold"),
            fill = FG,
            anchor = "w"
        )

        self.bar_album = self.canvas.create_text(
            137, 679,
            text = "",
            font = (FONT, 10),
            fill = FG,
            anchor = "w"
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
            self.prev_song
        )
        self.make_clickable(
            "next_btn",
            self.next_song
        )

        self.load_songs()

    def search_songs(self):
        query = self.search_entry.get()
        self.load_songs(search = query)

    def load_songs(self, search = ""):
        self.canvas.delete("song_row")
        self.songs = get_clean_tracks(limit = 5, offset = 0, search = search)

        for i, song in enumerate(self.songs):
            y = 154 + i * 89
            title = short_text(song.get("title") or "Unknown Title", 17)
            duration = song.get("duration") or "0:00"
            album = short_text(song.get("album") or "Unknown Album", 17)
            row_tag = f"song_row{i}"

            self.canvas.create_text(
                28, y,
                text = str (i + 1),
                font = (FONT, 11),
                fill = FG,
                anchor = "w",
                tags = ("song_row", row_tag)
            )

            self.canvas.create_rectangle(
                108, y - 25, 158, y + 25,
                fill="#d9d9d9",
                outline="",
                tags=("song_row", row_tag),
            )

            self.canvas.create_text(
                252, y,
                text=title,
                font=(FONT, 11),
                fill=FG,
                anchor="w",
                tags=("song_row", row_tag),
            )
            self.canvas.create_text(
                439, y,
                text=duration,
                font=(FONT, 11),
                fill=FG,
                anchor="w",
                tags=("song_row", row_tag),
            )
            self.canvas.create_text(
                581, y,
                text=album,
                font=(FONT, 11),
                fill=FG,
                anchor="w",
                tags=("song_row", row_tag),
            )

            self.make_clickable(
                row_tag,
                lambda idx=i: self.select_track(idx)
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

    def select_track(self, index):
        if not self.songs:
            return

        self.current_index = index % len(self.songs)
        song = self.songs[self.current_index]

        title = song.get("title") or "Unknown Title"
        artist = song.get("artist") or "Unknown Artist"
        album = song.get("album") or "Unknown Album"

        self.canvas.itemconfig(
            self.panel_title,
            text = short_text(title, 22)
        )

        self.canvas.itemconfig(
            self.panel_artist,
            text=short_text(artist, 28)
        )

        self.canvas.itemconfig(
            self.bar_title,
            text=short_text(title, 24)
        )

        self.canvas.itemconfig(
            self.bar_album,
            text=short_text(album, 30)
        )

    def prev_song(self):
        if self.songs:
            self.select_track(self.current_index - 1)

    def next_song(self):
        if self.songs:
            self.select_track(self.current_index + 1)


    def toggle_play(self):
        if self.playing == False:
            print("play")
            self.playing = True
            self.canvas.itemconfig("play_btn", image=self.pause_img)
        else:
            print("paused")
            self.playing = False
            self.canvas.itemconfig("play_btn", image=self.play_img)




