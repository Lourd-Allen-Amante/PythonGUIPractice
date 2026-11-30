import tkinter as tk
import threading
from config import *
from pages.base_page import BasePage
from services.pokeapi import fetch_pokemon_photo, get_round_question

class GamePage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file = str(IMG_DIR / "gamePage.png"))

        self.canvas = tk.Canvas(
            self,
            width=1090,
            height=760,
            highlightthickness=0,
        )
        self.canvas.pack(
            fill="both",
            expand=True,
        )
        self.canvas.create_image(
            0, 0,
            image=self.bg_image,
            anchor="nw",
        )

        self.score = 0
        self.wrong_count = 0
        self.current_round = None
        self.answered = False
        self.loading = False
        self.pokemon_photo = None

        self.canvas.create_text(
            155, 33,
            text="Game",
            font=(FONT, 20, "bold"),
            fill=FG,
            anchor="nw"
        )

        self.canvas.create_text(
            25, 27,
            text="Go \nback?",
            font=(FONT, 13, "bold", "underline"),
            fill=FG,
            anchor="nw",
            tags="back_link"
        )

        self.canvas.create_text(
            570, 139,
            text = "Who's That Pokemon?",
            font=(FONT, 27, "bold", "italic"),
            fill = FG,
            anchor="nw"
        )

        self.make_clickable("back_link", self.go_back)

        self.score_text_id = self.canvas.create_text(
            820, 32,
            text = "Score: 0",
            font = (FONT, 13,),
            fill = FG,
            anchor = "ne",
        )

        self.wrong_text_id = self.canvas.create_text(
            820, 60,
            text = "Wrong Answer: 0",
            font=(FONT, 13,),
            fill=FG,
            anchor="ne",
        )

        self.image_x = 290
        self.image_y = 385
        self.pokemon_img_id = self.canvas.create_image(
            self.image_x,
            self.image_y,
            image="",
            anchor="center",
        )
        self.status_text_id = self.canvas.create_text(
            self.image_x,
            self.image_y,
            text="",
            font=(FONT, 13, "bold"),
            fill=FG,
            anchor="center",
        )

        self.choice_ids = []
        choice_y_positions = [245, 315, 385]
        for idx, y_pos in enumerate(choice_y_positions):
            tag = f"choice_{idx}"
            text_id = self.canvas.create_text(
                650, y_pos,
                text=f"Selection {idx + 1}",
                font=(FONT, 18, "bold", "underline"),
                fill=FG,
                anchor="nw",
                tags=tag,
            )
            self.choice_ids.append(text_id)
            self.canvas.tag_bind(
                tag,
                "<Button-1>",
                lambda event, i=idx: self.select_choice(i),
            )
            self.canvas.tag_bind(
                tag,
                "<Enter>",
                lambda event: self.canvas.config(cursor="hand2"),
            )
            self.canvas.tag_bind(
                tag,
                "<Leave>",
                lambda event: self.canvas.config(cursor=""),
            )
        self.feedback_text_id = self.canvas.create_text(
            650, 465,
            text="",
            font=(FONT, 14, "bold"),
            fill=FG,
            anchor="nw",
        )
        self.canvas.create_text(
            650, 515,
            text="Next ->",
            font=(FONT, 15, "bold", "underline"),
            fill=FG,
            anchor="nw",
            tags="next_btn",
        )
        self.make_clickable("next_btn", self.load_next_round)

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
        if self.current_round is None and not self.loading:
            self.load_next_round()

    def load_next_round(self):
        if self.loading:
            return

        self.loading = True
        self.answered = False
        self.current_round = None
        self.pokemon_photo = None
        self.canvas.itemconfig(self.pokemon_img_id, image="")
        self.canvas.itemconfig(self.status_text_id, text="Loading Pokemon...")
        self.canvas.itemconfig(self.feedback_text_id, text="")

        for idx, text_id in enumerate(self.choice_ids):
            self.canvas.itemconfig(
                text_id,
                text=f"Selection {idx + 1}",
                fill=FG,
            )

        threading.Thread(target=self._fetch_round_worker, daemon=True).start()

    def _fetch_round_worker(self):
        round_data = get_round_question()
        photo = None
        if round_data is not None:
            try:
                photo = fetch_pokemon_photo(
                    round_data["image_url"],
                    max_size=(340, 260),
                )
            except Exception:
                photo = None

        self.after(0, lambda: self._apply_round_data(round_data, photo))

    def _apply_round_data(self, round_data, photo):
        self.loading = False

        if round_data is None or photo is None:
            self.canvas.itemconfig(
                self.status_text_id,
                text="Failed to load Pokemon.\nClick Next -> to retry.",
            )
            return

        self.current_round = round_data
        self.pokemon_photo = photo
        self.canvas.itemconfig(self.status_text_id, text="")
        self.canvas.itemconfig(self.pokemon_img_id, image=self.pokemon_photo)

        for idx, text_id in enumerate(self.choice_ids):
            self.canvas.itemconfig(
                text_id,
                text=round_data["choices"][idx],
                fill=FG,
            )

    def select_choice(self, choice_index):
        if self.answered or self.current_round is None or self.loading:
            return

        self.answered = True
        selected_name = self.current_round["choices"][choice_index]
        correct_name = self.current_round["answer"]

        if selected_name == correct_name:
            self.score += 1
            self.canvas.itemconfig(
                self.score_text_id,
                text=f"Score Counter: {self.score}",
            )
            self.canvas.itemconfig(
                self.choice_ids[choice_index],
                fill="#4CAF50",
            )
            self.canvas.itemconfig(
                self.feedback_text_id,
                text=f"Correct! It's {correct_name}.",
            )
        else:
            self.wrong_count += 1
            self.canvas.itemconfig(
                self.wrong_text_id,
                text=f"Wrong Answer Counter: {self.wrong_count}",
            )
            self.canvas.itemconfig(
                self.choice_ids[choice_index],
                fill="#FF5252",
            )
            for idx, text_id in enumerate(self.choice_ids):
                if self.current_round["choices"][idx] == correct_name:
                    self.canvas.itemconfig(text_id, fill="#4CAF50")
            self.canvas.itemconfig(
                self.feedback_text_id,
                text=f"Wrong! Answer: {correct_name}.",
            )

    def go_back(self):
        self.controller.show_page("selection")