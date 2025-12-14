from typing import List

# Question class and Quiz class have strong cohesion, so are in the same file
# Just data objects with no functions

class Question:
    def __init__(self, text: str):
        self.text = text

class Quiz:
    def __init__(self, questions: List[Question]):
        self.questions = questions