import unittest
from backend.quiz.quiz import Question, Quiz

class TestQuizAndQuestion(unittest.TestCase):

    def test_question_text(self):
        q = Question("Test question?")

        """
        Actual test:
        Test that the Question object stores the correct string
        """
        self.assertEqual(q.text, "Test question?")

    def test_quiz_questions_list(self):
        q1 = Question("Q1")
        q2 = Question("Q2")
        quiz = Quiz([q1, q2])

        """
        Actual tests:
        Test that the Quiz object holds the the correct number of Question objects
        Test that the first question is first and the second question is second in the list
        Test that each question in the list is an object of the Question class
        """
        self.assertEqual(len(quiz.questions), 2)

        self.assertIs(quiz.questions[0], q1)
        self.assertIs(quiz.questions[1], q2)

        for q in quiz.questions:
            self.assertIsInstance(q, Question)


if __name__ == "__main__":
    unittest.main()
