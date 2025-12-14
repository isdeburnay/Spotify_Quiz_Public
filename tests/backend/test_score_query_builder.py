import unittest
from backend.scoring.score_query_builder import ScoreQueryBuilder


class TestScoreQueryBuilder(unittest.TestCase):

    def setUp(self):
        self.builder = ScoreQueryBuilder()

    def test_build_returns_sql_string(self):
        # Simplified input
        targets = {
            "acousticness": 0.5,
            "danceability": 0.7,
            "loudness": -5,
            "valence": 0.6,
            "tempo": 120
        }

        sql = self.builder.build(targets)

        """
        Actual tests:
        Test that the build() function returns a string
        Test that the SQL string contains a SELECT command
        Test that the features found in the target dict are in the SQL string
        Test that the score (1 - average distance) is found in the SQL string
        Test that the SQL string contains ORDER BY score DESC to have the best tracks at the top
        """
        self.assertIsInstance(sql, str)
        self.assertIn("SELECT t.spotify_track_id", sql)

        for feature in targets.keys():
            self.assertIn(feature, sql)

        self.assertIn("1 - (", sql)
        self.assertIn("ORDER BY score DESC", sql)


if __name__ == "__main__":
    unittest.main()
