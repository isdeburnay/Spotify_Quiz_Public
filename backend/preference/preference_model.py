from typing import List, Dict

# PreferenceModel class converts quiz answers with answer_weights into a normalised value that maps to feature_ranges

class PreferenceModel:

    QUESTION_TO_FEATURE = [
        "acousticness",
        "danceability",
        "loudness",
        "valence",
        "tempo"
    ]

    ANSWER_WEIGHTS = {
        "strongly disagree": 0.0,
        "disagree": 0.25,
        "neutral": 0.5,
        "agree": 0.75,
        "strongly agree": 1.0,
    }

    # The actual ranges of the features from the data we extracted
    # This is used to normalize the features to a value between 0 and 1
    FEATURE_RANGES = {
        "acousticness": (0.00000629, 0.987),
        "danceability": (0.149, 0.974),
        "loudness": (-24.639, -1.18),
        "valence": (0.0381, 0.967),
        "tempo": (65.18, 209.942),
    }

    def to_target_values(self, answers: List[str]) -> Dict[str, float]:
        targets: Dict[str, float] = {}

        for i, answer in enumerate(answers):
            feature = self.QUESTION_TO_FEATURE[i]
            weight = self.ANSWER_WEIGHTS.get(answer.lower())
            if weight is None:
                raise ValueError(f"Invalid answer: {answer}")
            min_val, max_val = self.FEATURE_RANGES[feature]
            targets[feature] = min_val + weight * (max_val - min_val)

        return targets