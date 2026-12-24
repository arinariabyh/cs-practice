import csv

#Читает CSV и возвращает список словарей
def load_tracks(path="data/spotify_tracks.csv"):
    rows = []
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                "track_id": r["track_id"],
                "track_name": r["track_name"],
                "artist": r["track_artist"],
                "popularity": int(r["track_popularity"]),
                "release_date": r["release_date"],
                "release_year": int(r["release_year"]),
                "genre": r["playlist_genre"],
                "danceability": float(r["danceability"]),
                "energy": float(r["energy"]),
                "valence": float(r["valence"]),
                "tempo": float(r["tempo"]),
                "duration_ms": int(r["duration_ms"]),
            })
    return rows