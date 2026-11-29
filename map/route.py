"""Fetch the road routes (the rental van days) from the public OSRM router into route.json.

Run from this folder:  python3 route.py
Trains are not routed: build_map.py draws them as dotted lines. London days were on foot, the Tube, and buses, so they get no lines.
Points are (lat, lon).
"""
import json
import subprocess
import time

P = {
    "bristol": (51.4545, -2.5879), "gadfield": (51.9966, -2.3290), "moreton": (51.9898, -1.7006), "broadway": (52.0366, -1.8600),
    "gloucester": (51.8675, -2.2468), "snowshill": (52.0040, -1.8570), "evesham": (52.0920, -1.9470), "bigpit": (51.7725, -3.1050),
    "stfagans": (51.4865, -3.2720), "cardiff": (51.4822, -3.1812), "cheddar": (51.2820, -2.7660),
}
# key: (stops in order, label)
SEG = {
    "d4": (["bristol", "gadfield", "moreton"], "Day 4: Bristol to Gadfield Elm and Moreton-in-Marsh"),
    "d5": (["moreton", "broadway", "gloucester", "snowshill", "evesham", "moreton"], "Day 5: the Cotswolds and Gloucester"),
    "d6": (["moreton", "bigpit", "stfagans", "cardiff"], "Day 6: Big Pit, St Fagans, Cardiff"),
    "d7": (["cardiff", "bristol"], "Day 7: Cardiff to Bristol"),
    "d8": (["bristol", "cheddar", "bristol"], "Day 8: Cheddar Gorge"),
}
out = {}
for k, (seq, label) in SEG.items():
    co = ";".join(f"{P[s][1]},{P[s][0]}" for s in seq)
    url = f"https://router.project-osrm.org/route/v1/driving/{co}?overview=full&geometries=geojson"
    d = json.loads(subprocess.run(["curl", "-s", "-A", "trip-map-builder/1.0", url], capture_output=True, text=True, timeout=90).stdout)
    r = d["routes"][0]
    out[k] = {"label": label, "coords": [[round(x, 5), round(y, 5)] for x, y in r["geometry"]["coordinates"]],
              "km": round(r["distance"] / 1000), "hours": round(r["duration"] / 3600, 1),
              "legs": [round(l["distance"] / 1000) for l in r["legs"]]}
    print(k, out[k]["km"], "km", out[k]["hours"], "h", out[k]["legs"])
    time.sleep(1.2)
json.dump({"points": P, "routes": out}, open("route.json", "w"))
