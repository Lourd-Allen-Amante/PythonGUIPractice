import re
import requests
from urllib.parse import quote
from io import BytesIO
from PIL import Image, ImageOps

CURATED_ITEMS = [
    ("his_girl_friday", "Movie"),
    ("TheChristmasCarolastoldbyVincentPrice", "TV Show"),
    ("house_on_haunted_hill_ipod", "Movie"),
    ("tales_of_tomorrow_09_the_crystal_egg", "TV Show"),
    ("TheStranger_0", "Movie"),
    ("3StoogesPilot", "TV Show"),
    ("abraham_lincoln", "Movie"),
    ("Cavalcade_Of_Stars", "TV Show"),
    ("suddenly", "Movie"),
    ("DateWithTheAngels-1950sFamilySitcom-ChristmasEpisode", "TV Show"),
    ("The_Pied_Piper_of_Hamelin", "Movie"),
    ("SherlockHolmes-TheCaseoftheShyBallerina", "TV Show"),
]

FORMAT_PRIORITY = ["512Kb MPEG4", "h.264", "MPEG4", "h.264 IA"]

def pick_video_file(files):
    for wanted in FORMAT_PRIORITY:
        for f in files:
            if f.get("format") == wanted and f.get("name", "").endswith(".mp4"):
                return f["name"]
    return None

def clean_description(text):
    if isinstance(text, list):
        text = " ".join(text)
    text = re.sub(r"<[^>]+>", " ", text or "")
    return " ".join(text.split())

def get_item(identifier, item_type):
    url = f"https://archive.org/metadata/{identifier}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as e:
        print("Archive error", e)
        return None

    video_name = pick_video_file(data.get("files", []))
    if video_name is None:
        return None

    meta = data.get("metadata", {})
    return{
        "id" : identifier,
        "title" : meta.get("title", identifier),
        "type" : item_type,
        "description" : clean_description(meta.get("description")) or "No description provided.",
        "poster": f"https://archive.org/services/img/{identifier}",
        "video_url": f"https://archive.org/download/{identifier}/{quote(video_name)}"
    }

def get_poster(url, width, height):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        image = Image.open(BytesIO(response.content)).convert("RGB")
        return ImageOps.contain(image, (width, height))
    except (requests.RequestException, OSError) as e:
        print("Poster error", e)
        return None























