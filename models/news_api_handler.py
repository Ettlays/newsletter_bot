import os
from dotenv import load_dotenv
import requests

load_dotenv()
token = os.getenv("GNEWS_API_TOKEN")

def get_latest_news_by_category(category: str):
    response = requests.get(f"https://gnews.io/api/v4/top-headlines?category={category}&apikey={token}&lang=ru")

    if response.status_code == 200:
        return response.json()["articles"]
    else:
        raise ConnectionError(f"Api ответил кодом ответа: {response.status_code}")