# Movie & TV Show Recommender (Tkinter)

A single-file desktop app that suggests movies and TV shows from a built-in
local dataset of ~27 well-known titles. No internet connection, API key, or
external dependencies required — everything runs offline.

## Features
- Filter by **genre**, **mood**, **type** (Movie / TV Show), and **minimum rating**
- Smart matching: scores and ranks candidates, then randomly samples from the
  top-rated matches so you get variety on repeated clicks
- "Mark as Watched" so previously suggested titles won't repeat in the same session
- "Reset Watched List" to start fresh

## Requirements
- Python 3.x (tkinter ships with most standard Python installs)

## Run
```bash
python main.py
```

## How it works
All data lives in a small in-memory list of dictionaries (title, type, year,
rating, genres, moods) inside `main.py`. Selecting filters narrows the list,
candidates are sorted by rating, and the app randomly picks up to 5 from the
top 8 matches to keep suggestions fresh. Want more titles? Just add more
dictionaries to the `DATA` list at the top of the file.

## License
MIT
