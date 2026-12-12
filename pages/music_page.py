import tkinter as tk
from config import BG, FG, FONT, IMG_DIR
from pages.base_page import BasePage
from services.jamendo import get_clean_tracks, format_duration
from services.audio_player import AudioPlayer

def short_text(text, max_len):
    text = str(text)
    if len(text) > max_len:
        return text[: max_len - 3] + "..."
    return text

#For Pagination buttons
SONGS_PER_PAGE = 5
PAGE_BOX_Y = 599
PAGE_BOX_XS = [262, 314, 366, 418, 473, 525]
PREV_X = 195
NEXT_X = 589
BIG_HALF_W = 34
SMALL_HALF_W = 19
BOX_HALF_H = 18
BOX_COLOR = "#d9d9d9"

#For Player bar
BAR_X  = 124
BAR_Y = 694
TRACK_X1 = 335
TRACK_X2 = 655
TRACK_Y = 724

class MusicPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file=str(IMG_DIR / "musicPage.png"))
        self.play_img = tk.PhotoImage(file=str(IMG_DIR / "play.png"))
        self.pause_img = tk.PhotoImage(file=str(IMG_DIR / "pause.png"))
        self.prev_img = tk.PhotoImage(file=str(IMG_DIR / "prev.png"))
        self.next_img = tk.PhotoImage(file=str(IMG_DIR / "next.png"))
        self.player_bar_img = tk.PhotoImage(file=str(IMG_DIR / "playerBar.png"))

        self.playing = False
        self.current_index = 0
        self.total_seconds = 0
        self.player = AudioPlayer()
        self.page = 1
        self.current_search = ""
        self.is_dragging = False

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
            lambda event: self.go_back()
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
            lambda event: self.search_song()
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

        self.status_text = self.canvas.create_text(
            781, 490,
            text = "",
            font = (FONT, 10, "bold"),
            fill = "#FF6B6B",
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
        self.build_player_bar()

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

        self.build_pagination()
        self.load_songs()
        self.update_progress()

    def prev_page(self):
        if self.page > 1:
            self.load_songs(search = self.current_search, page = self.page - 1)

    def next_page(self):
        self.load_songs(search = self.current_search, page = self.page + 1)

    def make_page_box(self, x, half_width, tag, label):
        rect = self.canvas.create_rectangle(
            x - half_width, PAGE_BOX_Y - BOX_HALF_H,
            x + half_width, PAGE_BOX_Y + BOX_HALF_H,
            fill = BOX_COLOR,
            outline = "",
            tags = tag
        )
        text = self.canvas.create_text(
            x, PAGE_BOX_Y,
            text = label,
            font = (FONT, 11, "bold"),
            fill = "#1A1A1A",
            tags = tag
        )
        return rect, text

    def build_pagination(self):
        self.make_page_box(PREV_X, BIG_HALF_W, "prev_page", "Prev ")
        self.make_page_box(NEXT_X, BIG_HALF_W, "next_page", "Next ")
        self.make_clickable("prev_page", self.prev_page)
        self.make_clickable("next_page", self.next_page)

        self.page_rects = []
        self.page_labels  = []

        for i, x in enumerate(PAGE_BOX_XS):
            tag = f"page_box{i}"
            rect, label = self.make_page_box(x, SMALL_HALF_W, tag, str(i + 1))
            self.page_rects.append(rect)
            self.page_labels.append(label)
            self.make_clickable(tag, lambda idx = i: self.go_to_page_box(idx))

        self.update_pagination()

    def update_pagination(self):
        box_count = len(PAGE_BOX_XS)
        self.page_start = ((self.page - 1) // box_count) * box_count + 1

        for i in range(box_count):
            number = self.page_start + i

            if number == self.page:
                rect_color = "#2563EB"
                text_color = "white"
            else:
                rect_color = BOX_COLOR
                text_color = "#1A1A1A"

            self.canvas.itemconfig(self.page_labels[i], text = str(number), fill = text_color)
            self.canvas.itemconfig(self.page_rects[i], fill=rect_color)

    def go_to_page_box(self, idx):
        self.load_songs(search = self.current_search, page = self.page_start + idx)

    def search_song(self):
        query = self.search_entry.get()
        self.load_songs(search = query, page = 1)

    def go_back(self):
        self.reset_player()
        self.controller.show_page("selection")

    def load_songs(self, search = "", page = 1):
        offset = (page - 1) * SONGS_PER_PAGE
        new_songs = get_clean_tracks(
            limit = SONGS_PER_PAGE,
            offset = offset,
            search = search,
        )

        if not new_songs:
            if page == 1:
                self.canvas.delete("song_row")
                self.songs = []
                self.reset_player()
                self.show_status("No Songs Found.")
            else:
                self.show_status("No More Songs.")
            return

        self.songs = new_songs
        self.page = page
        self.current_search = search
        self.show_status("")
        self.update_pagination()
        self.canvas.delete("song_row")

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
    def show_status(self, text, color = "#FF6B6B"):
        self.canvas.itemconfig(self.status_text, text=text, fill = color)

    def set_playing(self, is_playing):
        self.playing = is_playing
        if is_playing:
            self.canvas.itemconfig("play_btn", image = self.pause_img)
        else:
            self.canvas.itemconfig("play_btn", image = self.play_img)

    def play_current_song(self):
        song = self.songs[self.current_index]
        self.show_status("Fetching...", FG)
        self.update_idletasks()
        ok = self.player.play(song.get("audio"))

        if ok:
            self.show_status("")
            self.set_playing(True)
        else:
            self.show_status("Can't play this song")
            self.set_playing(False)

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

        self.canvas.itemconfig(
            self.time_total,
            text = song.get("duration") or "0:00"
        )

        self.total_seconds = song.get("duration_seconds") or 0
        self.set_progress(0)

        self.play_current_song()

    def build_player_bar(self):
        self.canvas.create_image(
            BAR_X, BAR_Y,
            image = self.player_bar_img,
            anchor = "nw"
        )

        self.time_now = self.canvas.create_text(
            300, TRACK_Y,
            text = "0:00",
            font = (FONT, 10, "bold"),
            fill = FG,
            anchor = "center",
        )

        self.seek_area = self.canvas.create_rectangle(
            TRACK_X1 - 7, TRACK_Y - 12, TRACK_X2 + 7, TRACK_Y + 12,
            fill="#757575",
            outline="",
            tags="seek_area"
        )

        self.track_bg = self.canvas.create_rectangle(
            TRACK_X1, TRACK_Y - 3, TRACK_X2, TRACK_Y + 3,
            fill = "#4D4D4D",
            outline = "",
            tags="seek_area"
        )

        self.track_fill = self.canvas.create_rectangle(
            TRACK_X1, TRACK_Y - 3, TRACK_X1, TRACK_Y + 3,
            fill="#d9d9d9",
            outline="",
            tags="seek_area"
        )

        self.knob = self.canvas.create_oval(
            TRACK_X1 - 7, TRACK_Y - 7, TRACK_X1 + 7, TRACK_Y + 7,
            fill="#FFFFFF",
            outline="",
            tags="seek_area"
        )

        self.time_total = self.canvas.create_text(
            695, TRACK_Y,
            text="0:00",
            font=(FONT, 10, "bold"),
            fill=FG,
            anchor="center",
        )

        self.canvas.tag_bind(
            "seek_area",
            "<Button-1>",
            self.on_seek_press
        )

        self.canvas.tag_bind(
            "seek_area",
            "<B1-Motion>",
            self.on_seek_drag
        )

        self.canvas.tag_bind(
            "seek_area",
            "<ButtonRelease-1>",
            self.on_seek_release
        )

        self.canvas.tag_bind(
            "seek_area",
            "<Enter>",
            lambda event: self.canvas.config(cursor="hand2")
        )
        self.canvas.tag_bind(
            "seek_area",
            "<Leave>",
            lambda event: self.canvas.config(cursor="")
        )


    def set_progress(self, seconds):
        if self.total_seconds > 0:
            ratio = min(seconds / self.total_seconds, 1)
        else:
            ratio = 0

        x = TRACK_X1 + ratio * (TRACK_X2 - TRACK_X1)

        self.canvas.coords(self.track_fill, TRACK_X1, TRACK_Y - 3, x, TRACK_Y + 3)
        self.canvas.coords(self.knob, x - 7, TRACK_Y - 7, x + 7, TRACK_Y + 7)
        self.canvas.itemconfig(self.time_now, text = format_duration(seconds))

    def update_progress(self):
        if self.playing and not self.is_dragging:
            if self.player.is_busy():
                self.set_progress(self.player.get_position())
            else:
                self.reset_player()

        self.after(200, self.update_progress)

    def reset_player(self):
        self.player.stop()
        self.set_playing(False)
        self.set_progress(0)

    def x_to_seconds(self, event_x):
        x = min(max(event_x, TRACK_X1), TRACK_X2)
        ratio = (x - TRACK_X1) / (TRACK_X2 - TRACK_X1)
        return ratio * self.total_seconds

    def on_seek_press(self, event):
        if self.total_seconds <= 0 or self.player.current_url is None:
            return

        self.is_dragging = True
        seconds = self.x_to_seconds(event.x)
        self.set_progress(seconds)

    def on_seek_drag(self, event):
        if not self.is_dragging:
            return
        seconds = self.x_to_seconds(event.x)
        self.set_progress(seconds)

    def on_seek_release(self, event):
        if not self.is_dragging:
            return
        self.is_dragging = False
        seconds = self.x_to_seconds(event.x)
        if self.player.seek(seconds):
            self.set_playing(True)
            self.set_progress(seconds)

    def prev_song(self):
        if self.songs:
            self.select_track(self.current_index - 1)

    def next_song(self):
        if self.songs:
            self.select_track(self.current_index + 1)


    def toggle_play(self):
       if not self.songs:
           self.show_status("No songs to play")
           return

       if self.player.current_url is None:
           self.select_track(self.current_index)
       elif self.playing:
           self.player.pause()
           self.set_playing(False)
       else:
           self.player.resume()
           self.set_playing(True)




