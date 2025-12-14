import unittest
from unittest.mock import MagicMock # Found here https://docs.python.org/3/library/unittest.mock.html
# Used this alot too https://www.geeksforgeeks.org/python/unit-testing-python-unittest/


from backend.generator.playlist_generator import PlaylistGenerator
from backend.tracks.track import Playlist


# To test this class, we need "mocked" TrackRepository and PreferenceModel objects to make a mock PlaylistGenerator object
# PlaylistGenerator also instantiates an object of ScoreQueryBuilder, so we instantiate a mock one here

class TestPlaylistGenerator(unittest.TestCase):

    def setUp(self):
        self.mock_repo = MagicMock()
        self.mock_pref_model = MagicMock()

        self.generator = PlaylistGenerator(
            repo=self.mock_repo,
            pref_model=self.mock_pref_model
        )

        # Mock the query builder's build method, skip the calc but just return SQL
        self.generator.query_builder.build = MagicMock(return_value="FAKE_SQL")

    def test_generate_playlist_returns_playlist(self):
        fake_tracks = ["track1", "track2", "track3"]
        self.mock_repo.fetch_scored.return_value = fake_tracks

        target_values = {"energy": 0.8}

        playlist = self.generator.generate_playlist(target_values, playlist_size=2)

        """
        Actual tests:
        > Test if the playlist is an instance of the class Playlist
        > Test if the length of the playlist is what we set it to above
        > Test if the "save playlist" function is called only once
        """
        self.assertIsInstance(playlist, Playlist)
        self.assertEqual(len(playlist), 2)
        self.mock_repo.save_playlist.assert_called_once()

if __name__ == "__main__":
    unittest.main()
