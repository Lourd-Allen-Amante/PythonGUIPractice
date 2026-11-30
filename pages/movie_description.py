import tkinter as tk
from config import *
from pages.base_page import BasePage
import threading
from PIL import ImageTk
from services.archive import get_poster


#For Poster Image Showcase
POSTER_W = 336
POSTER_H = 460

class MovieDescriptionPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file=str(IMG_DIR /"movieDescription.png"))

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
            0, 0,
            image = self.bg_image,
            anchor = "nw",
        )

        self.poster_box = self.canvas.create_rectangle(
            51, 150, 51 + POSTER_W, 150 +POSTER_H,
            fill = "#d9d9d9",
            outline = ""
        )

        self.poster_img_item = self.canvas.create_image(
            51 + POSTER_W / 2, 150 + POSTER_H / 2,
            anchor = "center",
        )

        self.poster_cache = {}
        self.current_url = None
        self.poster_result = None
        self.poll_id = None

        self.canvas.create_text(
            155, 33,
            text="Movie Description",
            font=(FONT, 20, "bold"),
            fill=FG,
            anchor="nw"
        )

        self.canvas.create_text(
            25, 27,
            text = "Go \nback?",
            font = (FONT, 13, "bold", "underline"),
            fill = FG,
            anchor = "nw",
            tags = "back_link"
        )

        self.make_clickable("back_link", self.go_back)

        self.title_text = self.canvas.create_text(
            421, 145,
            text="",
            font=(FONT, 28, "bold"),
            fill=FG,
            anchor="nw",
            width=530,
        )

        self.desc_text = self.canvas.create_text(
            421, 215,
            text="",
            font=(FONT, 12),
            fill=FG,
            anchor="nw",
            width=530,
        )

        self.watchNow_btn = tk.Button(
            self,
            text = "Watch Now",
            font=(FONT, 12, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command= self.watch_now
        )

        self.canvas.create_window(
            101, 635,
            window = self.watchNow_btn,
            anchor = "nw",
            width= 236,
            height = 43,
        )

    def show_poster(self, url):
        self.current_url = url
        self.poster_result = None
        self.canvas.itemconfig(self.poster_img_item, image = "")

        if self.poll_id is not None:
            self.after_cancel(self.poll_id)
            self.poll_id = None

        if not url:
            return

        if url in self.poster_cache:
            self.canvas.itemconfig(self.poster_img_item, image=self.poster_cache[url])
            return

        threading.Thread(target=self.poster_worker, args=(url,), daemon=True).start()
        self.check_poster()

    def poster_worker(self, url):
        image = get_poster(url, POSTER_W, POSTER_H)
        self.poster_result = (url, image)

    def check_poster(self):
        result = self.poster_result
        if result is None or result[0] != self.current_url:
            self.poll_id = self.after(100, self.check_poster)
            return

        self.poll_id = None
        url, image = result
        if image is None:
            return

        photo = ImageTk.PhotoImage(image)
        self.poster_cache[url] = photo
        self.canvas.itemconfig(self.poster_img_item, image=photo)

    def on_show(self):
        item = self.controller.selected_item
        if item is None:
            return

        self.canvas.itemconfig(self.title_text, text= item["title"])

        x1, y1, x2, y2 = self.canvas.bbox(self.title_text)
        self.canvas.coords(self.desc_text, 421, y2 + 20)

        description = item.get("description") or "No description available."
        self.canvas.itemconfig(self.desc_text, text = description[:1200])

        self.show_poster(item.get("poster"))

    def watch_now(self):
        item = self.controller.selected_item
        if item is None:
            return
        self.controller.show_page("movie_player")

    def go_back(self):
        self.controller.show_page("movies")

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