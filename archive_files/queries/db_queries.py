"""
answers to questions on quiz:
- strongly disagree
- disagree
- neutral
- agree
- strongly agree

questions so far:
- 1) You prefer songs that feel more natural and acoustic, or more electronic and polished?
- 2) You prefer songs that make you want to move and dance
- 3) You prefer softer, more gentle tracks over bold, high-energy ones
- 4) You prefer dark and moody songs over bright and cheery ones
- 5) You prefer slow and relaxing songs over fast, energetic ones


-- finding the min, max range of each audio feature to aid with querying
import csv
import os


DB_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # locating /db/ folder
file_path = os.path.join(DB_DIR, "data", "tracks.csv")

acousticness = []
danceability = []
loudness = []
valence = []
tempo = []

with open(file_path, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        acousticness.append(float(row['acousticness']))
        danceability.append(float(row['danceability']))
        loudness.append(float(row['loudness']))
        valence.append(float(row['valence']))
        tempo.append(float(row['tempo']))

def stats(values):
    return min(values), max(values)

print("acousticness:", stats(acousticness))
print("danceability:", stats(danceability))
print("loudness:", stats(loudness))
print("valence:", stats(valence))
print("tempo:", stats(tempo))

- acousticness: (6.29e-06, 0.987)
- danceability: (0.149, 0.974)
- loudness: (-24.639, -1.18)
- valence: (0.0381, 0.967)
- tempo: (65.18, 209.942)

"""

import random
import mysql.connector
from mysql.connector import Error
from config.config import DB_CONFIG

class DatabaseManager: # handles MySQL database connections and queries

    def __init__(self):
        self.db_config = DB_CONFIG  # use config.py dictionary

    def connect(self): # tries connecting to MySQL using config dictionary
        try:
            return mysql.connector.connect(**self.db_config) # unpacks dictionary into keyword arguments
        except Error as e:
            print("MySQL connection error:", e)
            return None

    def fetch_songs(self):
        conn = self.connect()
        if conn is None:
            return []

        cursor = conn.cursor(dictionary=True) # returns rows as dicts not tuples
        query = """
            SELECT spotify_track_id, name, artist_id,
                   acousticness, danceability, loudness, valence, tempo
            FROM tracks
            WHERE danceability > 0.1
              AND tempo BETWEEN 60 AND 210
              AND loudness BETWEEN -30 AND -1
        """
        cursor.execute(query)
        songs = cursor.fetchall()
        cursor.close()
        conn.close()
        return songs

    def save_playlist(self, playlist):
        conn = None
        cursor = None
        try:
            conn = self.connect()
            if conn is None:
                return

            cursor = conn.cursor()
            cursor.execute("TRUNCATE TABLE recommendations") # truncates table each time its run so table is empty for new songs to be inserted
            insert_query = "INSERT INTO recommendations (spotify_track_id) VALUES (%s)" # inserts new songs into now empty table
            data = [(song["spotify_track_id"],) for song in playlist]
            cursor.executemany(insert_query, data)
            conn.commit()
        except Error:
            if conn:
                conn.rollback()
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

class SongScorer: # handles mapping quiz answers to target values and scoring songs

# min-max values for each song feature
    feature_ranges = {
        "acousticness": (0.00000629, 0.987),
        "danceability": (0.149, 0.974),
        "loudness": (-24.639, -1.18),
        "valence": (0.0381, 0.967),
        "tempo": (65.18, 209.942),
    }

# maps quiz answers to numerica weights
    answer_weights = {
        "strongly disagree": 0.0,
        "disagree": 0.25,
        "neutral": 0.5,
        "agree": 0.75,
        "strongly agree": 1.0,
    }

# convert quiz answer into numeric target for a feature
# example: if answer = agree (0.75 weight) and acousticness range is 0.0 -1.0, target = 0.75
    def get_target_value(self, answer, feature):
        weight = self.answer_weights[answer.lower()]
        min_val, max_val = self.feature_ranges[feature]
        return min_val + weight * (max_val - min_val)

# calculate how close a song is to the target features
# for each feauture: compute the difference from target, convert to a normalised score between 0 and 1 and then return the average score across all features
    def score_song(self, song_item, target_values):
        scores = []
        for feature, target in target_values.items():
            min_val, max_val = self.feature_ranges[feature]
            range_size = max_val - min_val
            diff = abs(song_item[feature] - target)
            score = max(0, 1 - (diff / range_size))
            scores.append(score)
        return sum(scores) / len(scores)


class PlaylistGenerator: # generates playlists based on quiz answers using SongScorer and DatabaseManager

    question_to_feature = {
        "q1": "acousticness",
        "q2": "danceability",
        "q3": "loudness",
        "q4": "valence",
        "q5": "tempo",
    }

# create instances of DatabaseManager and SongScorer so the playlist generator can use them
    def __init__(self):
        self.db_manager = DatabaseManager()
        self.scorer = SongScorer()

    def generate_playlist(self, user_answers, playlist_size=10):
        # map answers to target feature values
        target_values = {
            self.question_to_feature[q]: self.scorer.get_target_value(ans, self.question_to_feature[q])
            for q, ans in user_answers.items()
        }

        print("\nIDEAL TARGET VALUES:")
        for feature, val in target_values.items():
            print(f"{feature}: {val}")

        # fetch songs and score them
        candidates = self.db_manager.fetch_songs()
        if not candidates:
            print("No songs available in database!")
            return []

        for song in candidates:
            song["score"] = self.scorer.score_song(song, target_values)

        # sort by score descending
        candidates.sort(key=lambda s: s["score"], reverse=True)

        # take top 50 and shuffle
        top_candidates = candidates[:50]
        random.shuffle(top_candidates)
        final_playlist = top_candidates[:playlist_size]

        # save playlist to DB
        self.db_manager.save_playlist(final_playlist)
        return final_playlist

