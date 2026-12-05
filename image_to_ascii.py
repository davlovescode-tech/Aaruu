#!/usr/bin/env python3
"""Convert a photo (for example, a face) into ASCII art.

Usage:
    python image_to_ascii.py friend.jpg
    python image_to_ascii.py friend.jpg --width 120 --invert
    python image_to_ascii.py friend.jpg --out friend.txt
"""

import argparse
import sys

from PIL import Image, ImageOps

# Characters ordered from darkest to lightest.
CHARS = "@%#*+=-:. "

# Terminal characters are about twice as tall as they are wide,
# so we squash the height to keep the face from looking stretched.
CHAR_ASPECT = 0.5


def image_to_ascii(path, width=100, invert=False, contrast=True):
    img = Image.open(path)
    img = ImageOps.exif_transpose(img)  # fix phone-photo rotation
    img = img.convert("L")  # grayscale

    if contrast:
        img = ImageOps.autocontrast(img)

    w, h = img.size
    new_height = max(1, int(width * (h / w) * CHAR_ASPECT))
    img = img.resize((width, new_height), Image.LANCZOS)

    chars = CHARS[::-1] if invert else CHARS
    scale = (len(chars) - 1) / 255

    rows = []
    for y in range(new_height):
        row = "".join(chars[int(img.getpixel((x, y)) * scale)] for x in range(width))
        rows.append(row)
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser(description="Turn a photo into ASCII art.")
    parser.add_argument("image", help="path to the photo (jpg, png, ...)")
    parser.add_argument("--width", type=int, default=100,
                        help="characters per line (default 100)")
    parser.add_argument("--invert", action="store_true",
                        help="swap light and dark (use this on a white terminal)")
    parser.add_argument("--no-contrast", action="store_true",
                        help="skip automatic contrast boost")
    parser.add_argument("--out", help="also save the art to this text file")
    args = parser.parse_args()

    try:
        art = image_to_ascii(args.image, args.width, args.invert, not args.no_contrast)
    except FileNotFoundError:
        sys.exit(f"Could not find the image: {args.image}")

    print(art)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(art + "\n")
        print(f"\nSaved to {args.out}")


if __name__ == "__main__":
    main()
