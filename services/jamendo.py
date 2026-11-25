import os
import requests
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("JAMENDO_CLIENT_ID")
BASE_URL = "https://api.jamendo.com/v3.0/tracks/"

def format_duration(seconds):
    minutes = int(seconds) // 60
    rem_seconds = int(seconds) % 60
    return f"{minutes}:{rem_seconds:02d}"

def get_tracks(limit=5, offset=0, search= ""):
    params ={
        "client_id": CLIENT_ID,
        "format": "json",
        "limit": limit,
        "offset": offset,
    }

    if search.strip():
        params["search"] = search.strip()

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["results"]
    except (requests.RequestException, ValueError) as e:
        print("Jamendo error", e)
        return []

def get_clean_tracks(limit = 5, offset = 0, search = ""):
    raw_tracks = get_tracks(limit=limit, offset=offset, search=search)
    clean_tracks = []

    for track in raw_tracks:
        clean_tracks.append({
            "id" : track.get("id"),
            "title" : track.get("name"),
            "artist" : track.get("artist_name"),
            "album": track.get("album_name"),
            "duration" : format_duration(track.get("duration", 0)),
            "duration_seconds" : int(track.get("duration", 0) or 0),
            "audio" : track.get("audio"),
        })

    return clean_tracks