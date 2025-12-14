from typing import List

# Track class and Playlist class have strong cohesion, so are in the same file
# Originally, we were not going to implement a Track class as tracks are stored in the DB
# But it was useful to store Track information while doing other tasks

class Track:
    def __init__(self, spotify_id: str, name: str, artist_name = None, score: float = 0.0):
        self.spotify_id = spotify_id
        self.name = name
        self.artist_name = artist_name
        self.score = score

class Playlist(list):
    def add(self, track: Track):
        self.append(track)

    # This is a way to access each track in the playlist by turning a method into a read-only attribute
    @property
    def tracks(self):
        return self
