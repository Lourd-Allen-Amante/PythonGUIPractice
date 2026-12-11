# Media and Entertainment App

A desktop app made with **Python and Tkinter** for the ITL313-18 (SIA 2 LAB) Final Term Mini Project.
Users create an account, log in, and then choose to **watch movies and TV shows**, **listen to music**, or **play a Pokémon guessing game**. Everything plays inside the app window, with no redirect to a browser.

## Demo Showcase

<details open>
<summary><b>1. Authentication (Login & Register)</b></summary>
<br>
<p align="center">
  <img src="docs/demos/01_login_page.gif" alt="Login Page" width="720" /><br>
  <sub><b>Login Page</b></sub><br><br>
  <img src="docs/demos/02_register_page.gif" alt="Register Page" width="720" /><br>
  <sub><b>Register Page</b></sub>
</p>
</details>

<details>
<summary><b>2. Movies & TV Shows (Internet Archive + VLC)</b></summary>
<br>
<p align="center">
  <img src="docs/demos/03_movie_preview.gif" alt="Movies Catalog" width="720" /><br>
  <sub><b>Movies Catalog & Description</b></sub><br><br>
  <img src="docs/demos/03.1_movie_preview.gif" alt="Movie Player" width="720" /><br>
  <sub><b>Built-in VLC Video Player</b></sub>
</p>
</details>

<details>
<summary><b>3. Music Player (Jamendo API + pygame)</b></summary>
<br>
<p align="center">
  <img src="docs/demos/04_music_page.gif" alt="Music Player" width="720" /><br>
  <sub><b>Music Player & Track List</b></sub><br><br>
  <img src="docs/demos/04.1_music_search_bar.gif" alt="Music Search" width="720" /><br>
  <sub><b>Live Search & Pagination</b></sub>
</p>
</details>

<details>
<summary><b>4. Mini-Game: "Who's That Pokémon?" (PokéAPI)</b></summary>
<br>
<p align="center">
  <img src="docs/demos/05_game_page.gif" alt="Pokemon Game" width="720" /><br>
  <sub><b>Pokémon Guessing Game</b></sub>
</p>
</details>

## Features

| Feature | What it does | Source |
|---|---|---|
| **Login and Register** | Create an account and log in. Passwords are salted and hashed (PBKDF2-SHA256) before they are stored in SQLite. Plain-text passwords are never saved. | `sqlite3`, `hashlib` |
| **Movies and TV Shows** | A grid of public-domain movies and TV shows with posters and pagination. A description page for each title, and a built-in player with play/pause, ±10 s skip, a seek bar, and full screen. | [Internet Archive](https://archive.org) + VLC |
| **Music** | Browse and search free music, 5 songs per page with pagination. Play, pause, previous/next, and a player bar you can click or drag to seek. | [Jamendo API](https://developer.jamendo.com) + pygame |
| **Game: "Who's That Pokémon?"** | Guess the Pokémon from its picture out of 3 choices, with score and wrong-answer counters. | [PokéAPI](https://pokeapi.co) |

## Requirements

- **Python 3.10 or newer**
- **VLC media player** (the desktop app), which the Movies player needs
  - Linux Mint / Ubuntu: `sudo apt install vlc`
  - Windows: install from [videolan.org](https://www.videolan.org). Use the 64-bit VLC if your Python is 64-bit.
- **Tkinter**, which usually comes with Python
  - Linux Mint / Ubuntu, if it is missing: `sudo apt install python3-tk`
- An **internet connection**, because movies, music and the game are loaded live from the APIs
- A free **Jamendo Client ID**, which you get by signing up at [devportal.jamendo.com](https://devportal.jamendo.com)

## How to Install and Run

**1. Clone the repository**

```bash
git clone https://github.com/Lourd-Allen-Amante/PythonGUIPractice.git
cd PythonGUIPractice
```

**2. Create and activate a virtual environment** (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows
```

**3. Install the Python packages**

```bash
pip install -r requirements.txt
```

**4. Create a `.env` file** in the project folder, next to `Main.py`

```
JAMENDO_CLIENT_ID=your_client_id_here
```

> `.env` is in `.gitignore`, so every computer needs its own copy.

**5. Run the app**

```bash
python Main.py
```

> Always run it **from inside the project folder**. The database file `users.db` is created in the folder you run the command from.

## How to Use

1. **Sign Up.** On the Login page, click **Sign Up** and fill in your first name, last name, username and password. A new computer starts with no accounts, because `users.db` is not uploaded to GitHub.
2. **Log In** with the account you made.
3. **Choose an option** on the Selection page:
   - **Watch Movies.** Wait for the posters to load, click a poster, then click **Watch Now**. Use the controls under the video, or the ⛶ button for full screen.
   - **Listen to Music.** Click a song to play it. Type in the search box and press **Enter** to search. Use the page boxes to see more songs, and click or drag the player bar to jump to a part of the song.
   - **Play a game.** Click the name you think matches the Pokémon, then click **Next ->** for a new round.
4. Use **Go back?** at the top-left of any page to return, and **Log out** on the Selection page.

## Project Structure

```
PythonGUIPractice/
├── Main.py                 # Starts the app
├── app.py                  # Main window; creates and switches between pages
├── config.py               # Shared colors, font and image folder path
├── requirements.txt
├── assets/images/          # Page backgrounds and button icons
├── pages/                  # One file per screen
│   ├── base_page.py        # Parent class of every page
│   ├── login_page.py
│   ├── register_page.py
│   ├── selection_page.py
│   ├── movies_page.py      # Poster grid + pagination
│   ├── movie_description.py
│   ├── movie_player.py     # VLC video player
│   ├── music_page.py       # Song list + player bar
│   └── game_page.py        # Who's That Pokémon?
└── services/               # Logic with no UI (APIs, database, security)
    ├── db.py               # SQLite users table
    ├── security.py         # Password hashing and checking
    ├── archive.py          # Internet Archive movies
    ├── jamendo.py          # Jamendo songs
    ├── audio_player.py     # Music playback with pygame
    └── pokeapi.py          # Pokémon data and pictures
```

**Design idea:** `pages/` only handles what the user sees and clicks, and `services/` handles the data. A service never crashes the app on an error. It returns `None`, `False` or an empty list, and the page decides which message to show.

## Troubleshooting

| Problem | Fix |
|---|---|
| Red text in the console while a movie plays (`libva`, `VDPAU`, `tls client error`) | These are VLC info and warning messages, not Python errors. If the video plays, you can ignore them. |
| Movie stays black or does not play | Make sure the VLC desktop app is installed and that its 64-bit/32-bit version matches Python. Check your internet connection. |
| "No Songs Found." | Check that `.env` exists and has a valid `JAMENDO_CLIENT_ID`, and check your internet connection. |
| Movies show "Unavailable" | The Internet Archive could not be reached. Change the page to try again. |
| Music has no sound | Check that the computer has a working audio output device. |
| "Invalid username or password" on a new computer | Accounts are saved per computer. Sign up again. |

## Known Limitations / Future Additions

- No album covers on the Music page yet
- The window freezes briefly while a song downloads, because pygame needs the whole mp3 first
- The movie list is a hand-picked set of 12 titles; live search is planned
- The window size is fixed at 1090 × 760

## Credits

- Movies and TV shows: [Internet Archive](https://archive.org) (public-domain collections)
- Music: [Jamendo](https://www.jamendo.com) (Creative Commons music)
- Pokémon data and art: [PokéAPI](https://pokeapi.co)
