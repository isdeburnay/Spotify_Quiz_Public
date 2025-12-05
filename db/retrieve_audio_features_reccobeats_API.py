# This script is here for demo purposes, it does not need to be run again.
#
# The ReccoBeats API and the Spotify API share an identical "get-audio-features" endpoint,
# so while the Spotify endpoint is Deprecated, the same data can be retrieved from ReccoBeats.
#
# This Python script uses the existing ""artist_ids_track_ids.csv" to call the ReccoBeats API,
# and retrieve values for each audio feature of the tracks in the ""artist_ids_track_ids.csv".
# This script then saves two csv files, "artists.csv" and "tracks.csv" that are then imported
# into MySQLWorkbench playlist_generator database using the "Tabe Data Import Wizard".

import requests
import csv
import time

# Input/Outputs
INPUT_CSV = "artist_ids_track_ids.csv"
ARTISTS_CSV = "artists.csv"
TRACKS_CSV = "tracks.csv"
FEATURE_COLS = ['acousticness', 'danceability', 'loudness', 'valence', 'tempo']

BASE_URL = "https://api.reccobeats.com/v1/audio-features"
HEADERS = {"Accept": "application/json"}
BATCH_SIZE = 40 # ReccoBeats API can do up to 40 tracks at once


# Load data once
with open(INPUT_CSV, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))


# Build artists list
artist_map = {}
artists_list = []

# The below mapping creates IDs that will be used to link the tables in the database
for row in rows:
    sp_artist_id = row.get("artist_id")
    if sp_artist_id and sp_artist_id not in artist_map:
        artist_map[sp_artist_id] = len(artist_map) + 1   # auto ID by length
        artists_list.append({
            "spotify_artist_id": sp_artist_id,
            "name": row.get("artist_name", "")
        })

# Write artists.csv
with open(ARTISTS_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["spotify_artist_id", "name"])
    writer.writeheader()
    writer.writerows(artists_list)

# Retrieve Audio Features from ReccoBeats API
track_features = {}

for i in range(0, len(rows), BATCH_SIZE):
    batch_ids = [r.get("song_id") for r in rows[i:i+BATCH_SIZE] if r.get("song_id")]
    if not batch_ids:
        continue

    response = requests.get(f"{BASE_URL}?ids={','.join(batch_ids)}", headers=HEADERS)
    response.raise_for_status()
    for item in response.json().get("content", []):
        track_id = item.get("href", "").split("/")[-1]
        if track_id:
            track_features[track_id] = {c: item.get(c, "") for c in FEATURE_COLS}

    time.sleep(0.5) #Prevent overloading the API


# Build tracks list
tracks_list = []
for row in rows:
    sp_track_id = row.get("song_id", "")
    sp_artist_id = row.get("artist_id", "")

    tracks_list.append({
        "artist_id": artist_map.get(sp_artist_id, ""),
        "name": row.get("song_name", ""),
        "spotify_track_id": sp_track_id,
        **track_features.get(sp_track_id, {})
    })

# Write tracks.csv
with open(TRACKS_CSV, "w", newline="", encoding='utf-8') as f:
    writer = csv.DictWriter(f,
        fieldnames=["artist_id", "name", "spotify_track_id"] + FEATURE_COLS)
    writer.writeheader()
    writer.writerows(tracks_list)

# Print both tables created successfully
print(f"Tables Created: {TRACKS_CSV}, {ARTISTS_CSV}")