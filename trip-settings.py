"""Settings for the England and Wales 2024 site, built with trip-kit (../travel/trip-kit).

Everything here is about this trip; the code that builds the pages, photos, and maps is shared in trip-kit.
Run from this folder:  python3 build.py   (see build.py for the other steps).
"""

# ---- Site
SITE = "https://andrewsouth.github.io/england-wales-2024/"
DESC = "The South family's Thanksgiving week in England and Wales, 2024: London, Windsor, the Cotswolds, Cardiff, and Cheddar Gorge."
BRAND = "England and Wales 2024"
OG_IMAGE = "parliament.jpg"      # social-preview photo, in images/

PAGES = [("index.html", "Tour"), ("london.html", "London"), ("west.html", "Windsor to Wales"), ("journal.html", "Journal")]
REGION_PAGES = {"london": "london.html", "west": "west.html"}
TITLE_PREFIX = "England - "      # trimmed from blog post titles
PRICE_SIGNS = r"[$£]"            # the price check catches $ or £ and a number
MAP_CREDITS = "Maps: relief and London basemap by Esri (with USGS, HERE, and Garmin); roads © OpenStreetMap contributors, routed with OSRM."

# ---- Photos
# PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
# photos in the order they appear in the post). To swap a photo, change its pair, move the old JPEG to the Trash,
# and run  python3 build.py photos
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

# Photo for each numbered stop
STOP_PHOTO = {"british-museum": "greatcourt", "harrods": "harrods", "trafalgar": "trafalgar", "proposal-tree": "tree",
              "buckingham": "buckingham", "westminster": "bigben", "southbank": "hearts", "borough": "borough", "spitalfields": "spitalfields",
              "hyde-park-chapel": "hydepark", "hamleys": "hamleys", "west-end": "lesmis",
              "windsor": "castle", "slough": "cake", "gadfield": "gadfield", "broadway": "broadway", "gloucester": "cloister",
              "snowshill": "snowshill", "evesham": "evesham", "big-pit": "bigpitcrew", "st-fagans": "stfagansgroup", "cardiff": "castlegroup",
              "cheddar": "gorgeview"}

# ---- Maps
# The whole trip, central London, and the West Country and Wales. London is flat, so it uses Esri's light gray
# street basemap instead of shaded relief. Trains (from data/trip.json) are dotted lines on the west and overview maps.
# bbox is (west, east, south, north); scale is the scale-bar length in km. See trip-kit/tripkit/maps.py for all keys.
MAPS = {
    "overview": {"bbox": (-4.1, 0.7, 50.95, 52.45), "zoom": 9, "base": "relief", "width": 1100, "scale": 50,
                 "routes": ["d4", "d5", "d6", "d7", "d8"],
                 "hubs": [("paddington", "London", "Days 1–2, fly in and home", -16, -30, "end"),
                          ("windsor", "Windsor", "Day 3", -10, 34, "end"),
                          ("bristol", "Bristol", "Grandma and Grandpa, Days 3, 7, 8", 18, 8, "start"),
                          ("moreton", "The Cotswolds", "Days 4–5", 18, -10, "start"),
                          ("big-pit", "Big Pit", "Day 6", -18, -10, "end"),
                          ("cardiff", "Cardiff", "Days 6–7", -18, 30, "end"),
                          ("cheddar", "Cheddar Gorge", "Day 8", 18, 22, "start")]},
    "london": {"bbox": (-0.190, -0.062, 51.4895, 51.5275), "zoom": 15, "base": "streets", "width": 1200, "scale": 1},
    "west": {"bbox": (-3.55, -0.32, 51.20, 52.20), "zoom": 10, "base": "relief", "width": 1400, "scale": 20,
             "routes": ["d4", "d5", "d6", "d7", "d8"]},
}
TRAINS_ON = ("west", "overview")
OVERVIEW_LABELS = [
    ('font-size="22" font-style="italic" letter-spacing="3" fill="#4d6a86" opacity=".85"', [(51.25, -3.75, "Bristol Channel")]),
    ('font-size="17" letter-spacing="4" fill="#3b4452" opacity=".6"', [(52.25, -3.55, "WALES"), (52.3, -0.9, "ENGLAND")]),
]

# Label positions: place id -> (dx, dy, anchor). Anything not listed goes to the right.
LABEL = {
    # London
    "paddington": (-16, -8, "end"), "flat": (16, -10, "start"), "british-museum": (18, -8, "start"), "harrods": (18, 10, "start"),
    "trafalgar": (18, 2, "start"), "proposal-tree": (0, -26, "middle"), "buckingham": (-18, 10, "end"), "westminster": (-10, 34, "end"),
    "southbank": (18, 10, "start"), "borough": (0, 34, "middle"), "spitalfields": (-18, 8, "end"), "hyde-park-chapel": (0, 38, "middle"),
    "hamleys": (-18, -8, "end"), "west-end": (0, -24, "middle"),
    # West
    "windsor": (-18, 26, "end"), "slough": (0, -24, "middle"), "bristol": (16, 22, "start"), "gadfield": (-18, 8, "end"),
    "moreton": (16, 8, "start"), "broadway": (16, -10, "start"), "gloucester": (-18, 8, "end"), "snowshill": (-18, 14, "end"),
    "evesham": (0, -24, "middle"), "big-pit": (-18, -8, "end"), "st-fagans": (-18, 22, "end"), "cardiff": (18, 18, "start"),
    "cheddar": (18, 8, "start"),
}

# ---- Routes (python3 build.py routes): the rental van days, from the public OSRM router.
# Trains are not routed (they are dotted lines). London days were on foot, the Tube, and buses, so they get no lines.
# Points are (lat, lon).
ROUTE_POINTS = {
    "bristol": (51.4545, -2.5879), "gadfield": (51.9966, -2.3290), "moreton": (51.9898, -1.7006), "broadway": (52.0366, -1.8600),
    "gloucester": (51.8675, -2.2468), "snowshill": (52.0040, -1.8570), "evesham": (52.0920, -1.9470), "bigpit": (51.7725, -3.1050),
    "stfagans": (51.4865, -3.2720), "cardiff": (51.4822, -3.1812), "cheddar": (51.2820, -2.7660),
}
# key: (stops in order, label)
ROUTE_SEGMENTS = {
    "d4": (["bristol", "gadfield", "moreton"], "Day 4: Bristol to Gadfield Elm and Moreton-in-Marsh"),
    "d5": (["moreton", "broadway", "gloucester", "snowshill", "evesham", "moreton"], "Day 5: the Cotswolds and Gloucester"),
    "d6": (["moreton", "bigpit", "stfagans", "cardiff"], "Day 6: Big Pit, St Fagans, Cardiff"),
    "d7": (["cardiff", "bristol"], "Day 7: Cardiff to Bristol"),
    "d8": (["bristol", "cheddar", "bristol"], "Day 8: Cheddar Gorge"),
}
