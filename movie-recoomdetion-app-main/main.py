"""
Movie & TV Show Recommender
A single-file Tkinter app that suggests movies/shows from a built-in
local dataset based on genre, mood, type, and minimum rating.
No internet connection or API key required.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import random

# ---------------------------------------------------------------------------
# Built-in dataset: title, type, year, rating, genres, moods
# ---------------------------------------------------------------------------
DATA = [
    {"title": "The Shawshank Redemption", "type": "Movie", "year": 1994, "rating": 9.3,
     "genres": ["Drama"], "moods": ["Thought-provoking", "Heartwarming"]},
    {"title": "Inception", "type": "Movie", "year": 2010, "rating": 8.8,
     "genres": ["Sci-Fi", "Thriller"], "moods": ["Mind-bending", "Intense"]},
    {"title": "The Office", "type": "TV Show", "year": 2005, "rating": 9.0,
     "genres": ["Comedy"], "moods": ["Funny", "Feel-good"]},
    {"title": "Breaking Bad", "type": "TV Show", "year": 2008, "rating": 9.5,
     "genres": ["Drama", "Thriller"], "moods": ["Intense", "Thought-provoking"]},
    {"title": "Spirited Away", "type": "Movie", "year": 2001, "rating": 8.6,
     "genres": ["Animation", "Fantasy"], "moods": ["Heartwarming", "Relaxing"]},
    {"title": "Get Out", "type": "Movie", "year": 2017, "rating": 7.7,
     "genres": ["Horror", "Thriller"], "moods": ["Scary", "Thought-provoking"]},
    {"title": "Friends", "type": "TV Show", "year": 1994, "rating": 8.9,
     "genres": ["Comedy", "Romance"], "moods": ["Funny", "Feel-good"]},
    {"title": "Interstellar", "type": "Movie", "year": 2014, "rating": 8.7,
     "genres": ["Sci-Fi", "Drama"], "moods": ["Mind-bending", "Thought-provoking"]},
    {"title": "Stranger Things", "type": "TV Show", "year": 2016, "rating": 8.7,
     "genres": ["Sci-Fi", "Horror"], "moods": ["Intense", "Scary"]},
    {"title": "La La Land", "type": "Movie", "year": 2016, "rating": 8.0,
     "genres": ["Romance", "Drama"], "moods": ["Heartwarming", "Relaxing"]},
    {"title": "The Mandalorian", "type": "TV Show", "year": 2019, "rating": 8.7,
     "genres": ["Sci-Fi", "Action"], "moods": ["Intense", "Feel-good"]},
    {"title": "Parasite", "type": "Movie", "year": 2019, "rating": 8.5,
     "genres": ["Thriller", "Drama"], "moods": ["Thought-provoking", "Intense"]},
    {"title": "Brooklyn Nine-Nine", "type": "TV Show", "year": 2013, "rating": 8.4,
     "genres": ["Comedy"], "moods": ["Funny", "Feel-good"]},
    {"title": "Mad Max: Fury Road", "type": "Movie", "year": 2015, "rating": 8.1,
     "genres": ["Action", "Sci-Fi"], "moods": ["Intense"]},
    {"title": "The Grand Budapest Hotel", "type": "Movie", "year": 2014, "rating": 8.1,
     "genres": ["Comedy", "Drama"], "moods": ["Funny", "Relaxing"]},
    {"title": "Planet Earth II", "type": "TV Show", "year": 2016, "rating": 9.5,
     "genres": ["Documentary"], "moods": ["Relaxing", "Thought-provoking"]},
    {"title": "The Conjuring", "type": "Movie", "year": 2013, "rating": 7.5,
     "genres": ["Horror"], "moods": ["Scary"]},
    {"title": "Ted Lasso", "type": "TV Show", "year": 2020, "rating": 8.8,
     "genres": ["Comedy", "Drama"], "moods": ["Feel-good", "Heartwarming"]},
    {"title": "Coco", "type": "Movie", "year": 2017, "rating": 8.4,
     "genres": ["Animation", "Fantasy"], "moods": ["Heartwarming", "Feel-good"]},
    {"title": "Sherlock", "type": "TV Show", "year": 2010, "rating": 9.1,
     "genres": ["Thriller", "Drama"], "moods": ["Thought-provoking", "Intense"]},
    {"title": "Knives Out", "type": "Movie", "year": 2019, "rating": 7.9,
     "genres": ["Thriller", "Comedy"], "moods": ["Thought-provoking", "Funny"]},
    {"title": "Avatar: The Last Airbender", "type": "TV Show", "year": 2005, "rating": 9.3,
     "genres": ["Animation", "Fantasy"], "moods": ["Heartwarming", "Feel-good"]},
    {"title": "The Pursuit of Happyness", "type": "Movie", "year": 2006, "rating": 8.0,
     "genres": ["Drama"], "moods": ["Heartwarming", "Thought-provoking"]},
    {"title": "Peaky Blinders", "type": "TV Show", "year": 2013, "rating": 8.8,
     "genres": ["Drama", "Thriller"], "moods": ["Intense"]},
    {"title": "Toy Story", "type": "Movie", "year": 1995, "rating": 8.3,
     "genres": ["Animation", "Comedy"], "moods": ["Heartwarming", "Feel-good"]},
    {"title": "Black Mirror", "type": "TV Show", "year": 2011, "rating": 8.7,
     "genres": ["Sci-Fi", "Thriller"], "moods": ["Mind-bending", "Thought-provoking"]},
    {"title": "Forrest Gump", "type": "Movie", "year": 1994, "rating": 8.8,
     "genres": ["Drama", "Romance"], "moods": ["Heartwarming", "Relaxing"]},
]

ALL_GENRES = sorted({g for m in DATA for g in m["genres"]})
ALL_MOODS = sorted({mo for m in DATA for mo in m["moods"]})


class RecommenderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie & TV Recommender")
        self.root.geometry("520x580")
        self.root.resizable(False, False)

        self.watched = set()
        self.current_matches = []

        tk.Label(root, text="What are you in the mood for?", font=("Arial", 16, "bold")).pack(pady=10)

        form = tk.Frame(root)
        form.pack(pady=5)

        tk.Label(form, text="Genre:").grid(row=0, column=0, sticky="e", padx=5, pady=4)
        self.genre_var = tk.StringVar(value="Any")
        ttk.Combobox(
            form, textvariable=self.genre_var, values=["Any"] + ALL_GENRES,
            width=22, state="readonly"
        ).grid(row=0, column=1, padx=5, pady=4)

        tk.Label(form, text="Mood:").grid(row=1, column=0, sticky="e", padx=5, pady=4)
        self.mood_var = tk.StringVar(value="Any")
        ttk.Combobox(
            form, textvariable=self.mood_var, values=["Any"] + ALL_MOODS,
            width=22, state="readonly"
        ).grid(row=1, column=1, padx=5, pady=4)

        tk.Label(form, text="Type:").grid(row=2, column=0, sticky="e", padx=5, pady=4)
        self.type_var = tk.StringVar(value="Any")
        ttk.Combobox(
            form, textvariable=self.type_var, values=["Any", "Movie", "TV Show"],
            width=22, state="readonly"
        ).grid(row=2, column=1, padx=5, pady=4)

        tk.Label(form, text="Min Rating:").grid(row=3, column=0, sticky="e", padx=5, pady=4)
        self.rating_var = tk.DoubleVar(value=0.0)
        tk.Scale(
            form, from_=0, to=9.5, resolution=0.5, orient="horizontal",
            variable=self.rating_var, length=220
        ).grid(row=3, column=1, padx=5, pady=4)

        tk.Button(
            root, text="Get Suggestions", font=("Arial", 12, "bold"),
            command=self.get_suggestions, bg="#4caf50", fg="white"
        ).pack(pady=10)

        self.results_box = tk.Listbox(root, width=62, height=12, font=("Arial", 11))
        self.results_box.pack(pady=5)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=8)
        tk.Button(
            btn_frame, text="Mark Selected as Watched", command=self.mark_watched, width=24
        ).pack(side=tk.LEFT, padx=5)
        tk.Button(
            btn_frame, text="Reset Watched List", command=self.reset_watched, width=20
        ).pack(side=tk.LEFT, padx=5)

        self.status_label = tk.Label(root, text="", fg="gray", wraplength=480)
        self.status_label.pack(pady=5)

    def get_suggestions(self):
        genre = self.genre_var.get()
        mood = self.mood_var.get()
        type_pref = self.type_var.get()
        min_rating = self.rating_var.get()

        candidates = []
        for movie in DATA:
            if movie["title"] in self.watched:
                continue
            if movie["rating"] < min_rating:
                continue
            if type_pref != "Any" and movie["type"] != type_pref:
                continue
            if genre != "Any" and genre not in movie["genres"]:
                continue
            if mood != "Any" and mood not in movie["moods"]:
                continue

            score = movie["rating"]
            candidates.append((score, movie))

        self.results_box.delete(0, tk.END)

        if not candidates:
            self.status_label.config(text="No matches found. Try loosening your filters.")
            self.current_matches = []
            return

        candidates.sort(key=lambda c: c[0], reverse=True)
        top_pool = candidates[:8]
        random.shuffle(top_pool)
        top_pool = top_pool[:5]

        self.current_matches = [m for _, m in top_pool]
        for movie in self.current_matches:
            line = (
                f"{movie['title']} ({movie['year']}) - {movie['type']} - "
                f"{movie['rating']}/10 - {', '.join(movie['genres'])}"
            )
            self.results_box.insert(tk.END, line)

        self.status_label.config(
            text=f"Found {len(candidates)} match(es) overall. Showing up to 5, picked randomly from the top-rated ones."
        )

    def mark_watched(self):
        selected = self.results_box.curselection()
        if not selected:
            messagebox.showinfo("No Selection", "Select a suggestion first.")
            return
        movie = self.current_matches[selected[0]]
        self.watched.add(movie["title"])
        self.status_label.config(text=f"Marked '{movie['title']}' as watched. It won't be suggested again.")

    def reset_watched(self):
        self.watched.clear()
        self.status_label.config(text="Watched list cleared.")


if __name__ == "__main__":
    root = tk.Tk()
    app = RecommenderApp(root)
    root.mainloop()
