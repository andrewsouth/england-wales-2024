# England and Wales 2024

The South family's Thanksgiving week in England and Wales (Nov 20 to 29, 2024), rebuilt as a small website from the family blog. Tour page, London, Windsor to Wales, and a journal that links every original post.

```bash
python3 build.py                  # rebuild the pages from src/ and data/trip.json
python3 build.py photos           # fetch any new photo picks from the blog
python3 build.py maps              # redraw the maps (then python3 build.py)
```

Built with trip-kit, the shared engine in the private `travel` repo (`../travel/trip-kit`); this repo's own settings are in `trip-settings.py`.
