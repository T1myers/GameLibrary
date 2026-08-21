import os
import requests
from dotenv import load_dotenv
import random

load_dotenv()
API_KEY = os.getenv('RAWG_API_KEY')
def get_cover(title):
    params = {
        'key': API_KEY,
        'search': title
    }
    response = requests.get(
        'https://api.rawg.io/api/games',
        params=params
    )
    data = response.json()
    if data['results']:
        game = data['results'][0]
        cover =  game.get('background_image','')
        screenshots_response = requests.get(
            f"https://api.rawg.io/api/games/{game['id']}/screenshots",
            params={'key': API_KEY}
        )
        screenshots_data = screenshots_response.json()
        if screenshots_data['results']:
            background = random.choice(screenshots_data['results'])['image']
        else:
            background = cover
        return cover, background
    return '', ''