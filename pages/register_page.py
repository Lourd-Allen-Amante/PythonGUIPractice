import tkinter as tk
from config import BG, FG, IMG_DIR, FONT
from pages.base_page import BasePage
from services.db import get_user, create_user
from services.security import hash_password

class RegisterPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        self.bg_image = tk.PhotoImage(file = str(IMG_DIR / "registerPage.png"))

        self.canvas = tk.Canvas(
            self,
            width = 1090,
            height = 760,
            highlightthickness = 0,
        )

        self.canvas.pack (
            fill = "both",
            expand = True
        )

        self.canvas.create_image(
            0, 0,
            image = self.bg_image,
            anchor = "nw"
        )

        self.canvas.create_text(
            795, 150,
            text = "Media and\nEntertainment",
            font = (FONT, 32, "bold"),
            fill = FG,
            justify = "center",
        )

        fields = [
            ("First Name", "firstName", 290, ""),
            ("Last Name", "lastName", 363, ""),
            ("User Name", "userName", 436, ""),
            ("Password", "password", 509, "*"),
            ("Confirm Password", "confirmPassword", 578, "*"),
        ]

        self.entries = {}

        for label, key, y, show in fields:
            self.canvas.create_text(
                618, y - 24,
                text = label,
                font = (FONT, 12, "bold"),
                fill = FG,
                anchor = "nw"
            )

            entry = tk.Entry(
                self,
                font = (FONT, 14),
                show = show,
                bd = 0,
                highlightthickness = 2,
                highlightbackground = "#cccccc",
                highlightcolor = "#0078D7",
                relief = "flat"
            )

            self.canvas.create_window(
                613, y,
                window = entry,
                anchor = "nw",
                width = 362,
                height = 39,
            )

            self.entries[key] = entry

        self.signup_button = tk.Button(
            self,
            text = "Sign Up",
            font = (FONT, 12, "bold"),
            bg =  "#2563EB",
            fg = "white",
            activebackground= "#1D4ED8",
            activeforeground= "white",
            relief = "flat",
            cursor = "hand2",
            command = self.signup
        )

        self.canvas.create_window(
            710, 642,
            window = self.signup_button,
            anchor = "nw",
            width = 160,
            height = 34,
        )

        self.message_text = self.canvas.create_text(
            794, 629,
            text = "",
            font = (FONT, 10, "bold"),
            fill = "#FF6B6B"
        )

        self.canvas.create_text(
            794, 705,
            text = "Already have an account?",
            font = (FONT, 11, "bold"),
            fill = FG
        )

        self.canvas.create_text(
            794, 724,
            text = "Login",
            font =(FONT, 11, "bold", "underline"),
            fill = FG,
            tags = "login_link"
        )

        self.canvas.tag_bind(
            "login_link",
            "<Button-1>",
            self.go_to_login
        )

        self.canvas.tag_bind(
            "login_link",
            "<Enter>",
            self.on_login_enter
        )

        self.canvas.tag_bind(
            "login_link",
            "<Leave>",
            self.on_login_leave
        )

    def signup(self):
        first_name = self.entries["firstName"].get().strip()
        last_name = self.entries["lastName"].get().strip()
        username = self.entries["userName"].get().strip()
        password = self.entries["password"].get()
        confirm_password = self.entries["confirmPassword"].get()

        if first_name == "" or last_name == "" or username == "" or password == "":
            self.show_message("Please fill in all fields")
            return

        if password != confirm_password:
            self.show_message("Password does not match")
            return

        if get_user(username) is not None:
            self.show_message("User already exists")
            return

        salt, password_hash = hash_password(password)
        create_user(first_name, last_name, username, salt, password_hash)

        self.clear_fields()
        self.show_message("")
        self.controller.show_page("login")

    def show_message(self, text):
        self.canvas.itemconfig(self.message_text, text = text)

    def go_to_login(self, event):
        self.controller.show_page("login")

    def on_login_enter(self, event):
        self.canvas.config(cursor = "hand2")

    def on_login_leave(self, event):
        self.canvas.config(cursor = "")

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, "end")




















