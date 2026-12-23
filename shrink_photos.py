# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow", "pillow-heif"]
# ///
"""Make web copies of photos/ in site/img/. Run with: uv run shrink_photos.py"""

import re
import sys
from pathlib import Path

from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()
ROOT = Path(__file__).parent
# parts of a photo to publish, as fractions (left, top, right, bottom)
CROPS = {
    "personal-crafting-knititing-far-shot.jpeg": (0.24, 0.465, 1, 1),  # leaves out bystanders
    "prop-1-wip-2b.jpeg": (0, 0.265, 1, 1),  # leaves out the window
}


def shrink(src: Path, out: Path) -> None:
    """Save an upright JPEG of at most 1600px with no hidden data such as GPS location."""
    with Image.open(src) as im:
        icc = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im).convert("RGB")
        if src.name in CROPS:
            im = im.crop([round(f * side) for f, side in zip(CROPS[src.name], im.size * 2)])
        im.thumbnail((1600, 1600))
        # a fresh image carries pixels only, none of the original's metadata
        clean = Image.new("RGB", im.size)
        clean.paste(im)
        clean.save(out, quality=82, optimize=True, progressive=True, icc_profile=icc)
    with Image.open(out) as check:
        assert not check.getexif() and "xmp" not in check.info, f"hidden data left in {out}"
        print(f"{src.name} -> {out.name} {check.width}x{check.height} {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    photos = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "photos"
    out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "site" / "img"
    out_dir.mkdir(parents=True, exist_ok=True)
    used = set()
    for src in sorted(photos.iterdir()):
        if src.suffix.lower() in {".jpg", ".jpeg", ".png", ".heic", ".webp"}:
            name = re.sub(r"[^a-z0-9]+", "-", src.stem.lower()).strip("-")
            # two originals can share a name, such as a.JPG and a.jpeg
            while name in used:
                name += "-b"
            used.add(name)
            shrink(src, out_dir / f"{name}.jpg")
