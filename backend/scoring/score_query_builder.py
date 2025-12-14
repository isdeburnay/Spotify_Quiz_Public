from typing import Dict
from backend.preference.preference_model import PreferenceModel

"""
ScoreQueryBuilder class builds the 1 complex SQL query needed to score and select the recommendation tracks

Originally, the calculation was going to be done in SQL as this would be faster for thousands of tracks,
but the logic in Python was clearer to debug and is still fast for our <500 track database.
"""

class ScoreQueryBuilder:
    def __init__(self, feature_ranges=None):
        self.feature_ranges = feature_ranges or PreferenceModel.FEATURE_RANGES

    def build(self, targets: Dict[str, float]) -> str:
        """
        - For each feature, normalized distance = |track - target| / (max - min)
        - Average distances across features
        - Final similarity = 1 - avg_distance

        1 = very close fit
        0 = very bad fit
        (from testing it can usually get 10 tracks of about 0.6 or 0.7)
        """

        distance_terms = []
        for feature, target in targets.items():
            min_val, max_val = self.feature_ranges[feature]
            term = f"(ABS({feature} - {target}) / ({max_val} - {min_val}))"
            distance_terms.append(term)

        avg_distance_expr = "(" + " + ".join(distance_terms) + f") / {len(distance_terms)}"

        sql = f"""
        SELECT t.spotify_track_id, t.name AS track_name, a.name AS artist_name, (1 - {avg_distance_expr}) AS score
        FROM tracks t
        JOIN artists a ON t.artist_id = a.artist_id
        ORDER BY score DESC;
        """
        return sql
