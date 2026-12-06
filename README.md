# Aaruu

A tiny playful website for Aaruu, plus the ASCII art script it grew out of.

## The website

`index.html` is the whole site. It is a single file with no build step and no dependencies.
It plays out like a chat: a few small random games, then a finale where a portrait is drawn out of text characters.
There is no upload step. The portrait is stored inside `index.html` as a 120 x 74 grid of tone and colour values
(search for `FACE`), not as a photo file.

### Deploy on Netlify

1. In Netlify choose **Add new site → Import an existing project** and pick this repo.
2. Leave the build command empty and set the publish directory to `.` (the repo root).
3. Deploy.

To try it locally, open `index.html` in a browser.

To change the name or any of the messages, search `index.html` for `Aaruu` and for the `story()` function near the bottom of the file.

## ASCII script

Turn any photo into ASCII art in your terminal.

```bash
pip install pillow
python image_to_ascii.py friend.jpg
```

| Flag | What it does |
|------|--------------|
| `--width 120` | Characters per line. Bigger means more detail. |
| `--invert` | Swap light and dark. Try this on a dark terminal. |
| `--no-contrast` | Skip the automatic contrast boost. |
| `--out friend.txt` | Also save the art to a text file. |

Tips: use a clear, well-lit, front-facing photo cropped close to the face.
