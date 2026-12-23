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


def shrink(src: Path, out_dir: Path) -> Path:
    """Save an upright JPEG of at most 1600px with no hidden data such as GPS location."""
    out = out_dir / (re.sub(r"[^a-z0-9]+", "-", src.stem.lower()).strip("-") + ".jpg")
    with Image.open(src) as im:
        icc = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((1600, 1600))
        # a fresh image carries pixels only, none of the original's metadata
        clean = Image.new("RGB", im.size)
        clean.paste(im)
        clean.save(out, quality=82, optimize=True, progressive=True, icc_profile=icc)
    with Image.open(out) as check:
        assert not check.getexif() and "xmp" not in check.info, f"hidden data left in {out}"
        print(f"{src.name} -> {out.name} {check.width}x{check.height} {out.stat().st_size // 1024} KB")
    return out


if __name__ == "__main__":
    photos = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "photos"
    out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "site" / "img"
    out_dir.mkdir(parents=True, exist_ok=True)
    for src in sorted(photos.iterdir()):
        if src.suffix.lower() in {".jpg", ".jpeg", ".png", ".heic", ".webp"}:
            shrink(src, out_dir)
