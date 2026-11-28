import tkinter as tk
from config import BG, FG, FONT, IMG_DIR
from pages.base_page import BasePage
import math
from services.archive import  CURATED_ITEMS, get_item, get_poster
from PIL import ImageTk

def short_text(text, max_len):
    text = str(text)
    if len(text) > max_len:
        return text[: max_len - 3] + "..."
    return text


#For Poster Image Showcase
POSTER_W = 250
POSTER_H = 290
POSTER_XS = [65, 420, 775]
POSTER_YS = [88, 423]

#For Pagination Buttons
ITEMS_PER_PAGE = 6
PAGE_BOX_Y = 45
PAGE_BOX_XS = [519, 571]
PREV_X = 452
NEXT_X = 638
BIG_HALF_W = 34
SMALL_HALF_W = 19
BOX_HALF_H = 18
BOX_COLOR = "#d9d9d9"

class MoviesPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file=str(IMG_DIR / "movieSelectionPage.png"))

        self.page = 1
        self.total_pages = math.ceil(len(CURATED_ITEMS) / ITEMS_PER_PAGE)

        self.canvas = tk.Canvas(
            self,
            width=1090,
            height=760,
            highlightthickness=0
        )
        self.canvas.pack(
            fill="both",
            expand=True
        )

        self.canvas.create_image(
            0,
            0,
            image=self.bg_image,
            anchor="nw"
        )

        self.canvas.create_text(
            155, 33,
            text = "Movies",
            font = (FONT, 20, "bold"),
            fill = FG,
            anchor = "nw"
        )

        self.canvas.create_text(
            25, 27,
            text="Go \nback?",
            font=(FONT, 13, "bold", "underline"),
            fill=FG,
            anchor="nw",
            tags="back_link"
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

        self.poster_rects = []
        self.title_texts = []
        self.build_pagination()

        self.item_cache = {}
        self.poster_cache = {}
        self.poster_imgs = []
        #Poster Loop
        for row_y in POSTER_YS:
            for col_x in POSTER_XS:
                rect = self.canvas.create_rectangle(
                    col_x, row_y,
                    col_x + POSTER_W, row_y + POSTER_H,
                    fill = "#d9d9d9",
                    outline = "",
                )

                img = self.canvas.create_image(
                    col_x + POSTER_W / 2, row_y + POSTER_H / 2,
                    anchor = "center"
                )
                self.poster_imgs.append(img)

                title = self.canvas.create_text(
                    col_x + POSTER_W / 2, row_y + POSTER_H + 18,
                    text = "Movie Title",
                    font  = (FONT, 11, "bold"),
                    fill = FG,
                    anchor = "center",
                )

                self.poster_rects.append(rect)
                self.title_texts.append(title)

        self.loaded = False

    def go_back(self):
        self.controller.show_page("selection")

    def change_page(self, new_page):
        if new_page < 1 or new_page > self.total_pages:
            return
        self.page = new_page
        self.update_pagination()
        self.show_item()

    def prev_page(self):
        self.change_page(self.page - 1)

    def next_page(self):
        self.change_page(self.page + 1)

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
        self.page_labels = []

        for i, x in enumerate(PAGE_BOX_XS):
            tag = f"page_box{i}"
            rect, label = self.make_page_box(x, SMALL_HALF_W, tag, str(i + 1))
            self.page_rects.append(rect)
            self.page_labels.append(label)
            self.make_clickable(tag, lambda idx = i: self.go_to_page_box(idx))

        self.update_pagination()

    def update_pagination(self):
        box_count = len(PAGE_BOX_XS)
        self.page_start = ((self.page - 1 ) // box_count) * box_count + 1

        for i in range(box_count):
            number = self.page_start + i
            label_text  = str(number)

            if number > self.total_pages:
                rect_color = BG
                text_color = BG
                label_text = ""
            elif number == self.page:
                rect_color = "#2563EB"
                text_color = "white"
            else:
                rect_color = BOX_COLOR
                text_color = "#1A1A1A"

            self.canvas.itemconfig(self.page_labels[i], text=label_text, fill=text_color)
            self.canvas.itemconfig(self.page_rects[i], fill=rect_color)

    def go_to_page_box(self, idx):
        self.change_page(self.page_start + idx)

    def get_page_items(self):
        start = (self.page - 1) * ITEMS_PER_PAGE
        return CURATED_ITEMS[start:start + ITEMS_PER_PAGE]

    def load_item(self, identifier, item_type):
        if identifier in self.item_cache:
            return self.item_cache[identifier]

        item = get_item(identifier, item_type)
        if item is not None:
            self.item_cache[identifier] = item
        return item

    def show_item(self):
        for title in self.title_texts:
            self.canvas.itemconfig(title, text="Loading...")

        page_items = self.get_page_items()

        for i in range(ITEMS_PER_PAGE):
            text = ""
            photo = ""
            if i < len(page_items):
                identifier, item_type = page_items[i]
                item = self.load_item(identifier, item_type)
                if item is None:
                    text = "Unavailable"
                else:
                    text = short_text(item["title"], 28)
                    loaded = self.load_poster(item)
                    if loaded is not None:
                        photo = loaded
            self.canvas.itemconfig(self.title_texts[i], text=text)
            self.canvas.itemconfig(self.poster_imgs[i], image=photo)

    def load_poster(self, item):
        identifier = item["id"]
        if identifier in self.poster_cache:
            return self.poster_cache[identifier]

        image = get_poster(item["poster"], POSTER_W, POSTER_H)
        if image is None:
            return None

        photo = ImageTk.PhotoImage(image)
        self.poster_cache[identifier] = photo
        return photo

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

    def on_show(self):
        if not self.loaded:
            self.loaded = True
            self.show_item()



























