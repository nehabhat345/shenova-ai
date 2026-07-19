import re


def clean_answer(answer: str) -> str:
    """
    Normalize answers before submission.
    """

    answer = answer.strip()

    answer = re.sub(r"(?i)final answer[:\- ]*", "", answer)

    answer = answer.strip()

    if (
        len(answer) >= 2
        and answer[0] == answer[-1]
        and answer[0] in {"'", '"'}
    ):
        answer = answer[1:-1]

    return answer.strip()
