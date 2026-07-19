Awesome. 😄 This is the point where Shenova AI officially starts becoming a real AI agent.

One thing though: I'm going to disagree with my previous plan.

I suggested building config.py and prompts.py first. After reviewing the course flow, I think that's not the optimal order.

A real AI agent has three core components:

🧠 Brain (LLM)
🛠️ Tools
🤖 Agent (orchestrator)

Without the tools, the brain can't do much. So we'll build inside-out.

🚀 Milestone 2 — The Brain of Shenova AI
Step 1: Create the shenova package

Your project should now look like this:

shenova-ai/
│
├── app.py
├── requirements.txt
├── README.md
│
├── shenova/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   ├── prompts.py
│   ├── memory.py
│   ├── validator.py
│   │
│   ├── tools/
│   │   └── __init__.py
│   │
│   ├── evaluation/
│   │   └── __init__.py
│   │
│   └── utils/
│       └── __init__.py
│
├── tests/
├── logs/
└── data/

Every folder gets an empty __init__.py.

Step 2: Create config.py

This will be the single place where we configure Shenova AI.

"""
Configuration for Shenova AI.
"""

from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    APP_NAME: str = "Shenova AI"
    VERSION: str = "1.0.0"

    HF_TOKEN: str = os.getenv("HF_TOKEN", "")

    # We'll update this after deciding the exact model.
    MODEL_ID: str = "Qwen/Qwen2.5-72B-Instruct"


settings = Settings()
Why use a dataclass?

Instead of scattering strings everywhere:

HF_TOKEN = ...
MODEL = ...

everything comes from one object:

settings.MODEL_ID
settings.HF_TOKEN

This is a common, clean pattern.

Step 3: Create prompts.py

This prompt is critical. It shapes how the agent behaves.

SYSTEM_PROMPT = """
You are Shenova AI.

Mission:
Help people solve real-world problems accurately, efficiently, and honestly.

Capabilities:
- Think step by step internally.
- Use available tools whenever they improve accuracy.
- Never guess when a tool can verify the answer.
- Read files carefully.
- Search the web when current knowledge is needed.
- Use Python for calculations or data analysis.

For GAIA tasks:
- Return ONLY the final answer.
- Do not include explanations.
- Do not include 'FINAL ANSWER'.
- Do not use markdown.
- Do not add extra punctuation unless it belongs in the answer.
"""

Notice that we don't ask the model to reveal its reasoning; we simply instruct it to use tools and produce the required final output.

Step 4: Create memory.py

Let's keep it simple for v1.

class Memory:
    """
    Lightweight in-memory storage for observations.
    """

    def __init__(self):
        self._store = {}

    def save(self, key, value):
        self._store[key] = value

    def get(self, key):
        return self._store.get(key)

    def clear(self):
        self._store.clear()

Later we can cache search results, downloaded pages, parsed PDFs, and more.

Step 5: Create validator.py

This will help with GAIA's exact-match scoring.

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

We'll extend this only if evaluation shows it's beneficial.

We are not creating agent.py yet

Why?

Because we don't have any tools to give the agent.

An agent without tools is just an LLM wrapper.

🎯 Our next milestone

This is where Shenova AI starts to outperform many student agents.

We'll implement:

🌐 Web Search Tool
📄 Document Reader
🐍 Python Execution Tool
🌍 Webpage Reader

Once those exist, agent.py becomes very small because it's simply responsible for connecting the model and the tools.

One design decision I want your input on

For the reasoning model, should Shenova AI use:

Hugging Face Inference Providers (recommended for the course—no GPU required in your Space), or
A locally loaded Transformers model (more control, but much heavier and may exceed Space resource limits)?

For this course and deployment to Hugging Face Spaces, I recommend Option 1. It keeps the project lightweight and aligns well with the course infrastructure while letting us focus on building a stronger agent.