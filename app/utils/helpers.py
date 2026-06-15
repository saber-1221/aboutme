import webbrowser
import os
import sys
from pathlib import Path
from PIL import Image, ImageTk


def open_url(url):
    webbrowser.open_new(url)


def get_media_path(filename):
    current_file = Path(__file__).resolve()
    base_dir = current_file.parent.parent.parent
    media_dir = base_dir / "media"
    media_path = media_dir / filename

    if media_path.exists():
        return media_path

    cwd = Path.cwd()
    media_path = cwd / "media" / filename
    if media_path.exists():
        return media_path

    for parent in current_file.parents:
        media_path = parent / "media" / filename
        if media_path.exists():
            return media_path

    print(f"Ошибка: Изображение не найдено - {filename}")
    print(f"  Ищу в:")
    print(f"    - {base_dir / 'media' / filename}")
    print(f"    - {Path.cwd() / 'media' / filename}")
    print(f"  Текущая папка: {Path.cwd()}")
    print(f"  __file__: {__file__}")

    return None


def load_image(filename, size=None):
    image_path = get_media_path(filename)

    if image_path is None or not image_path.exists():
        print(f"Error: Cannot find image - {filename}")
        return None

    try:
        print(f"Loading image: {image_path}")
        img = Image.open(image_path)

        if size:
            img = img.resize(size, Image.Resampling.LANCZOS)

        photo = ImageTk.PhotoImage(img)
        print(f"Successfully loaded: {filename}")
        return photo
    except Exception as e:
        print(f"Error loading image {filename}: {e}")
        return None


def load_image_from_url(url, size=None):
    import requests
    from io import BytesIO

    try:
        print(f"Downloading image from: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        img = Image.open(BytesIO(response.content))

        if size:
            img = img.resize(size, Image.Resampling.LANCZOS)

        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"Error loading image from URL: {e}")
        return None