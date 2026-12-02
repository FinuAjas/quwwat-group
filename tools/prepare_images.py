"""Copies the renders and logos this site uses out of the Mountain Courtyard project and saves them as web-sized WebP.

Run from anywhere:  python tools/prepare_images.py [path-to-Mountain-Courtyard-project]
Each picture gets a large file (<name>.webp, at most 1920 px wide) and a small one (<name>-sm.webp, 960 px wide).
"""
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
MC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "Mountain Courtyard"
IMG = HERE / "assets" / "img"
RENDERS = MC / "tools" / "plan3" / "people-after"

# name -> source file in the Mountain Courtyard project
PICTURES = {
    "aerial": MC / "public/assets/images/hero-poster.webp",
    "planning": RENDERS / "beauty-top.png",
    "pool": RENDERS / "preset-swimming-pool.png",
    "wedding": MC / "docs/previews/people-wedding.jpg",
    "main-building": RENDERS / "spot-main-building.png",
    "amphitheatre": RENDERS / "preset-main-building.png",
    "play-area": MC / "docs/previews/people-play-area.jpg",
    "prayer-hall": RENDERS / "preset-prayer-hall.png",
    "recreation": RENDERS / "preset-recreation.png",
    "site-plan": MC / "public/assets/images/site-render.webp",
}


def save(im, path, width, quality=80):
    im = im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "WEBP", quality=quality, method=6)
    return im.size


def main():
    for name, src in PICTURES.items():
        im = Image.open(src)
        big = save(im, IMG / "photos" / f"{name}.webp", 1920, 78)
        small = save(im, IMG / "photos" / f"{name}-sm.webp", 960, 76)
        print(f"{name:14} {big} / {small}")
    # portrait crop of the aerial view for phones
    print("aerial-tall   ", save(Image.open(MC / "public/assets/images/hero-poster-mobile.webp"), IMG / "photos" / "aerial-tall.webp", 900, 76))

    # logos: trimmed, 112 px tall (crisp at the 40 px they are shown at, up to 2.8x screens)
    logos = {
        "quwwat-group-white": MC / "Logo/quwwat_group_logo_white.png",
        "quwwat-group-navy": MC / "Logo/quwwat_group_logo_navy.png",
        "mountain-courtyard-white": MC / "Logo/mountain_courtyard_logo_white.png",
        "mountain-courtyard": MC / "Logo/mountain_courtyard_logo.png",
    }
    for name, src in logos.items():
        im = Image.open(src).convert("RGBA")
        im = im.crop(im.getbbox())
        h = 112 if name.startswith("quwwat") else 200
        im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
        out = IMG / "brand" / f"{name}.webp"
        out.parent.mkdir(parents=True, exist_ok=True)
        im.save(out, "WEBP", quality=92, method=6)
        print(f"{name:26} {im.size}")


if __name__ == "__main__":
    main()
