import random
import requests
from PIL import Image, ImageOps, ImageTk
from io import BytesIO

POKEAPI_BASE = "https://pokeapi.co/api/v2/pokemon"


def fetch_pokemon_data(pokemon_id, timeout =15):
    url = f"{POKEAPI_BASE}/{pokemon_id}"
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    data = response.json()

    raw_name = data.get("name", "")
    name = raw_name.replace("-", " ").title()

    sprites = data.get("sprites", {})
    official_art = (
        sprites.get("other", {}).get("official-artwork", {}).get("front_default")
    )
    image_url = official_art or sprites.get("front_default")

    if not name or not image_url:
        return None

    return {
        "id" : data.get("id", pokemon_id),
        "name" : name,
        "image_url" : image_url
    }


def get_round_question(max_id=151):
    try:
        sampled_ids = random.sample(range(1, max_id + 1), 3)
        target_id = sampled_ids[0]

        target = fetch_pokemon_data(target_id)
        if target is None:
            return None

        choices = [target["name"]]
        for other_id in sampled_ids[1:]:
            other = fetch_pokemon_data(other_id)
            if other and other["name"] not in choices:
                choices.append(other["name"])

        while len(choices) < 3:
            fallback_id = random.randint(1, max_id)
            if fallback_id == target_id:
                continue
            extra = fetch_pokemon_data(fallback_id)
            if extra and extra["name"] not in choices:
                choices.append(extra["name"])

        random.shuffle(choices)

        return {
            "id" : target["id"],
            "answer" : target["name"],
            "image_url": target["image_url"],
            "choices": choices[:3],
        }
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return None

def fetch_pokemon_photo(image_url, max_size = (340, 260), timeout = 15):
    response = requests.get(image_url, timeout=timeout)
    response.raise_for_status()

    img = Image.open(BytesIO(response.content)).convert("RGBA")
    contained = ImageOps.contain(img, max_size, Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(contained)


