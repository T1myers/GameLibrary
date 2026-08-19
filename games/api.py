import os
import requests
from dotenv import load_dotenv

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
        return data['results'][0]['background_image']
    return ''