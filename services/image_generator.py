import requests
import uuid
from pathlib import Path
from urllib.parse import quote

IMAGE_DIR = Path("generated/images")
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

def generate_slide_image(prompt: str):
    filename = f"{uuid.uuid4().hex}.png"
    path = IMAGE_DIR / filename

    url = f"https://image.pollinations.ai/prompt/{quote(prompt)}"

    response = requests.get(url)

    with open(path, "wb") as f:
        f.write(response.content)

    return str(path)