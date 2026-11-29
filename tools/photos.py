"""Download the chosen photos from the family blog into images/<name>.jpg (max 1600 px wide).

Run from the repo root:  python3 tools/photos.py
PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
photos in the order they appear in the post). To swap a photo, change its pair, move the old JPEG to the Trash, and rerun.
python3 here has no HTTPS certificates set up, so this fetches through curl.
"""
import io
import json
import pathlib
import re
import subprocess

from PIL import Image, ImageOps

here = pathlib.Path(__file__).resolve().parent.parent
posts = json.loads((here / "data" / "blog-posts.json").read_text())

PICKS = {
    # travel days
    "setoff": (0, 3), "plane": (0, 8), "flyhome": (8, 55),
    # Day 1 London
    "paddington": (1, 2), "tube": (1, 4), "bmuseum": (1, 12), "greatcourt": (1, 20), "harrods": (1, 36), "stairwell": (1, 39),
    "lights": (1, 60),
    # Day 2 London
    "trafalgar": (2, 3), "treecouple": (2, 20), "tree": (2, 28), "buckingham": (2, 31), "gallery": (2, 43), "bigben": (2, 59),
    "parliament": (2, 66), "westminster": (2, 68), "hearts": (2, 64), "graffiti": (2, 70), "borough": (2, 75), "spitalfields": (2, 85),
    "hydepark": (2, 89), "hamleys": (2, 97), "lesmis": (2, 113), "phantom": (2, 118),
    # Day 3 Windsor, Slough
    "breakfast": (3, 10), "windsorgroup": (3, 14), "castle": (3, 17), "guard": (3, 28), "dollhouse": (3, 35), "cake": (3, 39),
    # Day 4 Bristol, Gadfield Elm
    "bristolchurch": (4, 0), "gadfield": (4, 3), "gadfieldin": (4, 6), "games": (4, 24),
    # Day 5 Cotswolds, Gloucester
    "pastries": (5, 1), "broadway": (5, 9), "gloucester": (5, 24), "cloister": (5, 59), "fishchips": (5, 76), "snowshill": (5, 90),
    "evesham": (5, 95),
    # Day 6 Wales
    "bigpit": (6, 4), "bigpitcrew": (6, 5), "stfagans": (6, 16), "stfagansgroup": (6, 23), "pies": (6, 40),
    # Day 7 Cardiff
    "cardiffcastle": (7, 1), "paddingtonbear": (7, 7), "keep": (7, 42), "keepgroup": (7, 43), "keeplaps": (7, 51), "mammoth": (7, 65),
    "welshcakes": (7, 71), "birthday": (7, 78), "castlegroup": (7, 40),
    # Day 8 Cheddar, back to London
    "goughs": (8, 0), "cave": (8, 11), "jacobs": (8, 21), "gorgeview": (8, 26), "cheese": (8, 28), "yorkshire": (8, 34), "train": (8, 45),
}

credits = []
for name, (pi, ii) in PICKS.items():
    post = posts[pi]
    url = re.sub(r"/(s\d+(-h)?|w\d+-h\d+)/", "/s1600/", post["images"][ii])
    out = here / "images" / f"{name}.jpg"
    credits.append({"name": name, "post": post["title"], "url": post["url"]})
    if out.exists():
        continue
    raw = subprocess.run(["curl", "-s", "-f", "-L", url], capture_output=True, check=True).stdout
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
    im.thumbnail((1600, 1600))
    im.save(out, quality=78, optimize=True, progressive=True)
    print(name, im.size, f"{out.stat().st_size // 1024} KB")
(here / "images" / "credits.json").write_text(json.dumps(credits, indent=1))
