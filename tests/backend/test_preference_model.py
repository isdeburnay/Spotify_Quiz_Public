import unittest

from backend.preference.preference_model import PreferenceModel


class TestPreferenceModel(unittest.TestCase):

    def setUp(self):
        self.model = PreferenceModel()

    def test_to_target_values_returns_targets(self):
        # Simplified input
        answers = [
            "strongly disagree",
            "neutral",
            "agree",
            "disagree",
            "strongly agree"
        ]

        targets = self.model.to_target_values(answers)

        """
        Actual tests:
        Test that targets is a dictionary/ an instance of the Dict class
        Test that one target is created per answer 
        Test that each target is a float 
        """
        self.assertIsInstance(targets, dict)
        self.assertEqual(len(targets), 5)

        for value in targets.values():
            self.assertIsInstance(value, float)

if __name__ == "__main__":
    unittest.main()
