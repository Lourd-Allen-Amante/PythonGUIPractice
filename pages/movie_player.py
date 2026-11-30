import tkinter as tk
from config import BG, FG, FONT, IMG_DIR
from pages.base_page import BasePage
import vlc
import sys

SKIP_SECONDS  = 10

def format_time(seconds):
    seconds = int(seconds)
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"

class MoviePlayerPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file=str(IMG_DIR / "moviePlayer.png"))
        self.rewind_img = tk.PhotoImage(file=str(IMG_DIR / "prev.png"))
        self.play_img = tk.PhotoImage(file=str(IMG_DIR / "play.png"))
        self.pause_img = tk.PhotoImage(file=str(IMG_DIR / "pause.png"))
        self.forward_img = tk.PhotoImage(file=str(IMG_DIR / "next.png"))
        self.fullscreen_img = tk.PhotoImage(file=str(IMG_DIR / "enlarge.png"))
        self.exit_fullscreen_img = tk.PhotoImage(file=str(IMG_DIR / "minimize.png"))

        self.playing = False
        self.is_dragging  = False
        self.fullscreen  = False

        self.canvas = tk.Canvas(
            self,
            width=1090,
            height=760,
            highlightthickness=0,
        )
        self.canvas.pack(fill="both", expand=True)

        self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw")
        self.rewind_button = self.make_button(self.rewind_img, self.rewind)
        self.play_button = self.make_button(self.play_img, self.toggle_play)
        self.forward_button = self.make_button(self.forward_img, self.forward)
        self.fullscreen_button = self.make_button(self.fullscreen_img, self.toggle_fullscreen)

        self.canvas.create_window(
            456, 731,
            window=self.rewind_button,
            anchor="center",
            tags = "player_controls"
        )

        self.canvas.create_window(
            544, 731,
            window=self.play_button,
            anchor="center",
            tags = "player_controls"
        )

        self.canvas.create_window(
            632, 731,
            window=self.forward_button,
            anchor="center",
            tags="player_controls"
        )

        self.canvas.create_window(
            972, 731,
            window=self.fullscreen_button,
            anchor="center",
            tags="player_controls"
        )

        self.canvas.create_text(
            90, 20,
            text="Go \nback?",
            font=(FONT, 11, "bold", "underline"),
            fill=FG,
            anchor="nw",
            tags=("back_link", "player_header")
        )
        self.make_clickable("back_link", self.go_back)

        self.canvas.create_text(
            200, 40,
            text="Movies",
            font=(FONT, 24, "bold"),
            fill=FG,
            anchor="w",
            tags = "player_header"
        )

        self.video_frame = tk.Frame(self.canvas, bg="#2D2D2D")
        self.video_win = self.canvas.create_window(
            91, 68,
            window=self.video_frame,
            anchor="nw",
            width=917,
            height=599
        )

        self.vlc_instance = vlc.Instance()
        self.vlc_player = self.vlc_instance.media_player_new()

        self.bar_width = 875
        self.progress_canvas = tk.Canvas(
            self.canvas,
            width=self.bar_width,
            height=12,
            bg=BG,
            highlightthickness=0
        )

        self.progress_canvas.bind(
            "<Button-1>",
            self.on_progress_click
        )

        self.progress_canvas.bind(
            "<B1-Motion>",
            self.on_progress_drag
        )

        self.progress_canvas.bind(
            "<ButtonRelease-1>",
            self.on_progress_release
        )

        self.canvas.create_window(107, 683, window=self.progress_canvas, anchor="nw")

        self.progress_track = self.progress_canvas.create_rectangle(
            0, 0, self.bar_width, 12,
            fill="#808080", outline=""
        )
        self.progress_fill = self.progress_canvas.create_rectangle(
            0, 0, 0, 12,
            fill="#d9d9d9", outline=""
        )

        self.time_label = tk.Label(
            self.canvas,
            text="0:00 / 0:00",
            font=(FONT, 10, "bold"),
            fg=FG, bg=BG
        )
        self.canvas.create_window(107, 731, window=self.time_label, anchor="w")

        self.update_progress()

    def make_button(self, image, command):
        return tk.Button(
            self.canvas,
            image=image,
            command=command,
            bg=BG,
            activebackground=BG,
            bd=0,
            relief="flat",
            highlightthickness=0,
            cursor="hand2"
        )

    def rewind(self):
        self.skip(-SKIP_SECONDS)

    def forward(self):
        self.skip(SKIP_SECONDS)

    def skip(self, seconds):
        if self.vlc_player.get_media() is None:
            return

        length = self.vlc_player.get_length()
        current = self.vlc_player.get_time()
        if length <= 0 or current < 0:
            return

        new_time = current + seconds * 1000
        new_time = max(0, min(new_time, length - 1000))

        self.vlc_player.set_time(new_time)
        self.set_progress(new_time / 1000, length / 1000)

    def toggle_play(self):
        if self.vlc_player.get_media() is None:
            return

        if self.playing:
            self.vlc_player.set_pause(1)
            self.set_playing(False)
        else:
            state = self.vlc_player.get_state()
            if state == vlc.State.Ended or state == vlc.State.Stopped:
                self.vlc_player.play()
            else:
                self.vlc_player.set_pause(0)
            self.set_playing(True)

    def toggle_fullscreen(self):
        if not self.fullscreen:
            self.fullscreen = True
            self.canvas.coords(self.video_win, 0, 0)
            self.canvas.itemconfig(self.video_win, width=1090, height=760)
            self.canvas.itemconfig("player_header", state="hidden")
            self.fullscreen_button.config(image=self.exit_fullscreen_img)

            self.canvas.tag_raise("player_controls")
            self.time_label.lift()
            self.rewind_button.lift()
            self.play_button.lift()
            self.forward_button.lift()
            self.fullscreen_button.lift()
            self.update_idletasks()
        else:
            self.exit_fullscreen()

    def exit_fullscreen(self):
        if not self.fullscreen:
            return

        self.fullscreen = False
        self.canvas.coords(self.video_win, 91, 68)
        self.canvas.itemconfig(self.video_win, width=917, height=599)
        self.canvas.itemconfig("player_header", state="normal")
        self.fullscreen_button.config(image=self.fullscreen_img)
        self.update_idletasks()

    def make_clickable(self, tag, command):
        self.canvas.tag_bind(
            tag,
            "<Button-1>",
            lambda event: command())

        self.canvas.tag_bind(
            tag,
            "<Enter>",
            lambda event: self.canvas.config(cursor="hand2"))

        self.canvas.tag_bind(
            tag,
            "<Leave>",
            lambda event: self.canvas.config(cursor=""))

    def on_show(self):
        item = self.controller.selected_item
        if item is None:
            return
        self.play_video(item["video_url"])

    def play_video(self, url):
        self.update_idletasks()
        if sys.platform.startswith("win"):
            self.vlc_player.set_hwnd(self.video_frame.winfo_id())
        else:
            self.vlc_player.set_xwindow(self.video_frame.winfo_id())
        media = self.vlc_instance.media_new(url)
        self.vlc_player.set_media(media)
        self.set_progress(0, 0)
        self.vlc_player.play()
        self.set_playing(True)

    def set_playing(self, state):
        self.playing = state
        if state:
            self.play_button.config(image=self.pause_img)
        else:
            self.play_button.config(image=self.play_img)

    def set_progress(self, current, total):
        if total <= 0 or current < 0:
            ratio = 0
            current = 0
            total = 0
        else:
            ratio = min(current / total, 1)

        self.progress_canvas.coords(
            self.progress_fill,
            0, 0, ratio * self.bar_width, 12
        )
        self.time_label.config(
            text=f"{format_time(current)} / {format_time(total)}"
        )

    def update_progress(self):
        if self.playing and not self.is_dragging:
            state = self.vlc_player.get_state()
            if state == vlc.State.Ended:
                self.reset_player()
            else:
                current = self.vlc_player.get_time() / 1000
                total = self.vlc_player.get_length() / 1000
                self.set_progress(current, total)

        self.after(200, self.update_progress)

    def on_progress_click(self, event):
        if self.vlc_player.get_media() is None:
            return

        length = self.vlc_player.get_length()
        if length <= 0:
            return

        x = max(0, min(event.x, self.bar_width))
        ratio = x / self.bar_width
        new_time = int(ratio * length)

        self.vlc_player.set_time(new_time)
        self.set_progress(new_time / 1000, length / 1000)

    def on_progress_drag(self, event):
        if self.vlc_player.get_media() is None:
            return

        length = self.vlc_player.get_length()
        if length <= 0:
            return

        self.is_dragging = True
        x = max(0, min(event.x, self.bar_width))
        ratio = x / self.bar_width
        preview_seconds = (ratio * length) / 1000
        self.set_progress(preview_seconds, length / 1000)

    def on_progress_release(self, event):
        if not self.is_dragging:
            return

        self.is_dragging = False

        if self.vlc_player.get_media() is None:
            return

        length = self.vlc_player.get_length()
        if length <= 0:
            return

        x = max(0, min(event.x, self.bar_width))
        ratio = x / self.bar_width
        new_time = int(ratio * length)

        self.vlc_player.set_time(new_time)
        self.set_progress(new_time / 1000, length / 1000)

    def reset_player(self):
        self.vlc_player.stop()
        self.set_playing(False)
        self.set_progress(0, 0)

    def go_back(self):
        self.exit_fullscreen()
        self.reset_player()
        self.controller.show_page("movie_description")