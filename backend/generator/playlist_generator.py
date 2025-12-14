from backend.preference.preference_model import PreferenceModel
from backend.scoring.score_query_builder import ScoreQueryBuilder
from backend.repository.track_repository import TrackRepository
from backend.tracks.track import Playlist

# PlaylistGenerator class generates playlists based off the results from user preferences.

class PlaylistGenerator:
    def __init__(self, repo: TrackRepository, pref_model: PreferenceModel):
        self.repo = repo
        self.pref_model = pref_model
        self.query_builder = ScoreQueryBuilder()

    # Runs query_builder which completes the calculations for scoring the recommendations
    # Fetches the songs, adds to a Playlist object which is just a list of tracks
    def generate_playlist(self, target_values, playlist_size: int = 10):
        sql = self.query_builder.build(target_values)
        tracks = self.repo.fetch_scored(sql)

        playlist = Playlist()
        for track in tracks[:playlist_size]:
            playlist.add(track)

        self.repo.save_playlist(playlist)  # Playlist is list-like
        return playlist