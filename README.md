# Photo to ASCII

Turn any photo, like a friend's face, into ASCII art in your terminal.

## Setup

```bash
pip install pillow
```

## Usage

```bash
python image_to_ascii.py friend.jpg
```

Options:

| Flag | What it does |
|------|--------------|
| `--width 120` | Characters per line. Bigger means more detail. |
| `--invert` | Swap light and dark. Try this on a white terminal. |
| `--no-contrast` | Skip the automatic contrast boost. |
| `--out friend.txt` | Also save the art to a text file. |

## Tips for a good result

- Use a clear, well-lit, front-facing photo, cropped close to the face.
- A plain background works best.
- Shrink your terminal font, or raise `--width`, for finer detail.
