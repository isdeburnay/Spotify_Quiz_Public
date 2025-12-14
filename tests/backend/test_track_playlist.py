import unittest
from backend.tracks.track import Track, Playlist

class TestTrackAndPlaylist(unittest.TestCase):

    def test_track_attributes(self):

        track = Track("id123", "Song Name", artist_name="Artist", score=0.85)

        """
        Actual tests:
        Test that the ID, track name, artist name, and score are all stored correctly in the Track object
        """
        self.assertEqual(track.spotify_id, "id123")
        self.assertEqual(track.name, "Song Name")
        self.assertEqual(track.artist_name, "Artist")
        self.assertEqual(track.score, 0.85)

    def test_playlist_add_and_tracks_property(self):
        playlist = Playlist()
        track1 = Track("id1", "Song 1")

        playlist.add(track1)

        """
        Actual tests:
        Test that a track was added to an empty playlist, so now there is 1 track in the playlist
        """
        self.assertEqual(len(playlist), 1)
        self.assertIsInstance(playlist[0], Track)
        self.assertEqual(playlist[0].spotify_id, "id1")


if __name__ == "__main__":
    unittest.main()
