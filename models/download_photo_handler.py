import requests
from io import BytesIO


def download_photo(url: str) -> BytesIO:
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=5)
    if response.status_code == 200:
        return BytesIO(response.content)
    else:
        raise ConnectionError("Failed to download photo. Status code: {}".format(response.status_code))