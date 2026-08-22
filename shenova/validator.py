from __future__ import annotations

import re


def remove_noise(text):

    if not text:
        return ""

    bad_patterns = [
        r"Answer:",
        r"Final answer:",
        r"FINAL ANSWER:",
        r"Explanation:.*",
        r"Reasoning:.*",
        r"Analysis:.*",
        r"I am an AI.*",
        r"You are an AI.*"
    ]

    for p in bad_patterns:
        text = re.sub(
            p,
            "",
            text,
            flags=re.I | re.S
        )

    text = text.replace("**", "")

    return text.strip()


def extract_number(text):

    match = re.search(
        r"-?\d+(?:\.\d+)?",
        text
    )

    return match.group(0) if match else text.strip()



def extract_city(text):

    text = text.strip()

    if "," in text:
        text = text.split(",")[0]

    text=text.replace(
        ".",
        ""
    )

    return text.strip()



def clean_list(text):

    text=text.replace(
        "\n",
        ","
    )

    text=text.replace(
        ";",
        ","
    )


    items=[]

    for x in text.split(","):

        x=x.strip()

        if not x:
            continue

        if x.lower() in [
            "answer",
            "final answer"
        ]:
            continue

        items.append(x)



    return ",".join(
        sorted(
            set(items),
            key=lambda x:x.lower()
        )
    )



def extract_name(text):

    text=remove_noise(text)

    lines=text.split("\n")

    for line in lines:

        line=line.strip()

        if line:
            return line


    return text.strip()



def clean_answer(answer,question=""):


    if not answer:
        return ""


    answer=remove_noise(answer)


    q=question.lower()



    # numbers

    if any(
        x in q
        for x in [
            "how many",
            "number",
            "total sales",
            "award number"
        ]
    ):
        return extract_number(answer)



    # city

    if "city name" in q:
        return extract_city(answer)



    # surname

    if "surname" in q:

        return extract_name(answer).split()[-1]



    # first name

    if "first name" in q:

        return extract_name(answer).split()[0]



    # comma lists

    if any(
        x in q
        for x in [
            "comma separated",
            "comma-delimited",
            "list of",
            "ingredients",
            "vegetables",
            "pitchers"
        ]
    ):

        return clean_list(answer)



    # chess

    if (
        "algebraic notation" in q
        or "chess position" in q
    ):

        moves=re.findall(
            r"[KQRBN]?[a-h]?[1-8]?x?[a-h][1-8][+#]?",
            answer
        )

        if moves:
            return moves[0]


    return answer.strip()