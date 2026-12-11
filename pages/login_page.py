import tkinter as tk
from config import BG, FG, IMG_DIR, FONT
from pages.base_page import BasePage
from services.db import get_user
from services.security import verify_password

class LoginPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file=str(IMG_DIR / "loginPage.png"))

        self.canvas = tk.Canvas(
            self,
            width=1090,
            height=760,
            highlightthickness=0
        )
        self.canvas.pack(
            fill = "both",
            expand = True
        )

        self.canvas.create_image(
            0,
            0,
            image =self.bg_image,
            anchor="nw"
        )

        self.canvas.create_text(
            840, 225,
            text="Media and\nEntertainment",
            font=(FONT, 32, "bold"),
            fill=FG,
            justify="center"
        )

        self.canvas.create_text(
            640, 346,
            text="Username",
            font=(FONT, 12, "bold"),
            fill=FG,
            anchor="nw"
        )
        self.username_entry = tk.Entry(
            self,
            font=(FONT, 14),
            bd=0,
            highlightthickness=2,
            highlightbackground="#cccccc",
            highlightcolor="#0078D7",
            relief="flat"
        )
        self.canvas.create_window(
            635, 370,
            window=self.username_entry,
            anchor="nw",
            width=362,
            height=39
        )

        self.canvas.create_text(
            641, 433,
            text="Password",
            font=(FONT, 12, "bold"),
            fill=FG,
            anchor="nw"
        )
        self.password_entry = tk.Entry(
            self,
            font=(FONT, 14),
            show="*",
            bd=0,
            highlightthickness=2,
            highlightbackground="#cccccc",
            highlightcolor="#0078D7",
            relief="flat"
        )
        self.canvas.create_window(
            635, 456,
            window=self.password_entry,
            anchor="nw",
            width=362,
            height=39
        )

        self.entries = {
            "username" : self.username_entry,
            "password" : self.password_entry
        }

        self.login_button = tk.Button(
            self,
            text="Login",
            font=(FONT, 12, "bold"),
            bg = "#2563EB",
            fg = "white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            command=self.login,
            cursor="hand2"
        )
        self.canvas.create_window(
            736, 524,
            window=self.login_button,
            anchor="nw",
            width=160,
            height=34
        )

        self.message_text = self.canvas.create_text(
            816, 575,
            text="",
            font=(FONT, 10, "bold"),
            fill="#FF6B6B"
        )

        self.canvas.create_text(
            816, 598,
            text="Don't have an account?",
            font=(FONT, 11, "bold"),
            fill=FG
        )

        self.canvas.create_text(
            816, 622,
            text="Sign Up",
            font=(FONT, 11, "bold", "underline"),
            fill=FG,
            tags="signup_link",

        )
        self.canvas.tag_bind(
            "signup_link",
            "<Button-1>",
            self.go_to_register,
        )

        self.canvas.tag_bind(
            "signup_link",
            "<Enter>",
            self.on_signup_enter,
        )

        self.canvas.tag_bind(
            "signup_link",
            "<Leave>",
            self.on_signup_leave
        )

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if username == "" or password == "":
            self.show_message("Please fill in all fields")
            return

        user = get_user(username)

        if user is None:
            self.show_message("Invalid username or password")
            return

        salt, stored_hash= user

        if verify_password(password, salt, stored_hash):
            self.clear_fields()
            self.show_message("")
            self.controller.show_page("selection")
        else:
            self.show_message("Invalid username or password")

    def show_message(self, text):
        self.canvas.itemconfig(self.message_text, text=text)

    def go_to_register(self, event):
        self.controller.show_page("register")

    def on_signup_enter(self, event):
        self.canvas.config(cursor="hand2")

    def on_signup_leave(self, event):
        self.canvas.config(cursor="")

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, "end")
