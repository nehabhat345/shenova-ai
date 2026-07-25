from __future__ import annotations

from typing import Optional, List

from smolagents import CodeAgent, TransformersModel

from .config import settings
from .prompts import SYSTEM_PROMPT
from .memory import Memory
from .validator import clean_answer

from .tools import (
    web_search,
    read_url,
    read_pdf,
    read_text_file,
    run_python,
)


class ShenovaAgent:

    def __init__(self):

        self.memory = Memory()

        self.model = TransformersModel(
            model_id=settings.MODEL_ID,
            device_map="auto",
            max_new_tokens=512,
        )


        self.agent = CodeAgent(
            tools=[
                web_search,
                read_url,
                read_pdf,
                read_text_file,
                run_python,
            ],
            model=self.model,
            max_steps=settings.MAX_STEPS,
            verbosity_level=1,
        )


    def solve(
        self,
        question: str,
        attached_files: Optional[List[str]] = None
    ):

        if attached_files:
            self.memory.save(
                "attached_files",
                attached_files
            )


        prompt = f"""
{SYSTEM_PROMPT}

You are Shenova AI, a GAIA benchmark solving agent.

Follow these rules:

- Do not invent facts.
- If you do not know something, use tools.
- Use web_search for current or unknown information.
- Use Python for calculations.
- Use document tools for file-based questions.
- Verify information before answering.
- Return only the final answer.

User task:

{question}

"""


        try:

            result = self.agent.run(prompt)

            return clean_answer(
                str(result)
            )


        except Exception as e:

            return f"Agent error: {str(e)}"