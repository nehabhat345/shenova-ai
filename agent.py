from prompts import SYSTEM_PROMPT
from utils import simple_response


class SahayaAgent:
    def __init__(self) -> None:
        self.system_prompt = SYSTEM_PROMPT

    def run(self, user_input: str) -> str:
        return simple_response(user_input, self.system_prompt)
