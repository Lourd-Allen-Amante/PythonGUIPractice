import tkinter as tk
from config import BG, IMG_DIR

class PlayerBar(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG, height=120)

        self.play_img = tk.PhotoImage(file=str(IMG_DIR / "play.png"))
        self.pause_img = tk.PhotoImage(file=str(IMG_DIR / "pause.png"))
        self.prev_img = tk.PhotoImage(file=str(IMG_DIR / "prev.png"))
        self.next_img = tk.PhotoImage(file=str(IMG_DIR / "next.png"))
        self.bar_img = tk.PhotoImage(file=str(IMG_DIR / "timestamp.png"))


        self.is_playing = False

        tk.Label(
            self,
            image=self.bar_img,
            bg=BG,
            bd=0
        ).place(x=5, y=45)

        self.play_button = self.make_button(self.play_img, self.toggle_play)
        self.play_button.place(x=580, y=14)

    def make_button (self, image, command):
        return tk.Button(
            self,
            image = image,
            command=command,
            activebackground=BG,
            bg="#1A1A1A",
            relief = "flat",
            highlightthickness=0,
            cursor="hand2"
        )
    def toggle_play(self):
        if self.is_playing == False:
            print("play")
            self.is_playing = True
            self.play_button.config(image=self.pause_img)
        else:
            print("paused")
            self.is_playing = False
            self.play_button.config(image=self.play_img)
