import requests
from io import BytesIO
from PIL import Image

def load_remote_image(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (ImageQualityAnalyzer)"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return Image.open(BytesIO(response.content)).convert("RGB")
