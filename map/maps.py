"""Shared settings for the maps: the whole trip, central London, and the West Country and Wales.

bbox is (west, east, south, north) in degrees. zoom is the tile zoom level. base is the Esri tile service.
London is flat, so it uses Esri's light gray street basemap instead of shaded relief.
"""
BASES = {"relief": "World_Shaded_Relief", "streets": "Canvas/World_Light_Gray_Base"}

MAPS = {
    "overview": {"bbox": (-4.1, 0.7, 50.95, 52.45), "zoom": 9, "base": "relief", "width": 1100},
    "london": {"bbox": (-0.190, -0.062, 51.4895, 51.5275), "zoom": 15, "base": "streets", "width": 1200},
    "west": {"bbox": (-3.55, -0.32, 51.20, 52.20), "zoom": 10, "base": "relief", "width": 1400},
}
