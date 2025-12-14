import unittest
from unittest.mock import MagicMock
from backend.repository.track_repository import TrackRepository
from backend.tracks.track import Track

# To test this class, we need a "mocked" connection to the database as most of the TrackRepository class is just db connection

class TestTrackRepository(unittest.TestCase):

    def test_fetch_scored_returns_track_objects(self):

        repo = TrackRepository(config={})

        fake_conn = MagicMock()
        fake_cursor = MagicMock()
        fake_cursor.fetchall.return_value = [
            {
                "spotify_track_id": "1",
                "track_name": "Song 1",
                "artist_name": "Artist 1",
                "score": 0.9
            }
        ]
        fake_conn.cursor.return_value = fake_cursor

        # Replace _connect() with our mock connection
        repo._connect = MagicMock(return_value=fake_conn)

        tracks = repo.fetch_scored("FAKE_SQL")

        """
        Actual tests:
        Test how many rows are in tracks (in the above, we only put in 1 row)
        Test that the first thing in tracks is an object of the Track class
        """
        self.assertEqual(len(tracks), 1)
        self.assertIsInstance(tracks[0], Track)


if __name__ == "__main__":
    unittest.main()
