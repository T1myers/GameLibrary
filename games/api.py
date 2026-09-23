import requests
import random

WORKER_URL = "https://autumn-fog-40e6.dan02fty.workers.dev"


def get_cover(title):
    params = {
        "search": title
    }

    response = requests.get(
        WORKER_URL,
        params=params
    )

    data = response.json()

    if data.get("results"):
        game = data["results"][0]

        cover = game.get("background_image", "")

        screenshots_response = requests.get(
            f"{WORKER_URL}/screenshots",
            params={
                "game_id": game["id"]
            }
        )

        screenshots_data = screenshots_response.json()

        if screenshots_data.get("results"):
            background = random.choice(
                screenshots_data["results"]
            )["image"]
        else:
            background = cover

        return cover, background

    return "", ""