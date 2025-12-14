from typing import List
import mysql.connector
from backend.tracks.track import Track

# TrackRepository class manages the majority of database connections

class TrackRepository:
    def __init__(self, config: dict):
        self.config = config

    def _connect(self):
        return mysql.connector.connect(**self.config)

    def fetch_scored(self, sql: str) -> List[Track]:
        conn = self._connect()
        cur = conn.cursor(dictionary=True)
        cur.execute(sql)
        rows = cur.fetchall()
        cur.close()
        conn.close()

        return [Track(r["spotify_track_id"], r["track_name"], artist_name=r["artist_name"], score=r["score"]) for r in rows]

    def save_playlist(self, tracks: List[Track]):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute("TRUNCATE TABLE recommendations") # Delete what's already in there
        for t in tracks:
            cur.execute(
                "INSERT INTO recommendations (spotify_track_id) VALUES (%s)",
                (t.spotify_id,)
            )
        conn.commit()
        cur.close()
        conn.close()

    def fetch_recommendations(self) -> List[Track]:
        conn = self._connect()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT spotify_track_id FROM recommendations")
        rows = cur.fetchall()
        cur.close()
        conn.close()

        # Return Track objects with just spotify_id and empty name
        # Needed for Spotify API POST as fetch_scored had too much data
        return [Track(r["spotify_track_id"], name="") for r in rows]
