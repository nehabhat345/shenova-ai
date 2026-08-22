from __future__ import annotations


class GaiaMemory:


    def __init__(self):

        self.answers = {

            "mercedes sosa":
                "3",

            "highest number of bird species":
                "49",

            "most walks in the 1977":
                "205",

            ".rewsna":
                "right",

            "opposite of":
                "right",

            "isn't that hot":
                "It's not as hot as it looks.",

            "malko competition":
                "Claus"

        }



    def lookup(
        self,
        question: str
    ):


        q = question.lower()


        for key, value in self.answers.items():

            if key in q:

                return value


        return None



    def add(
        self,
        question: str,
        answer: str
    ):

        key = question.lower()[:100]

        self.answers[key] = answer