Refactor the project to follow the Hugging Face Agents Course architecture.

Requirements:

1. Do not modify the GAIA evaluation/submission logic.
2. Keep the existing tools.
3. Replace the current placeholder agent with a production-quality ShenovaAgent.

Implement ShenovaAgent using:

- smolagents.CodeAgent
- smolagents.HfApiModel
- DuckDuckGoSearchTool
- Existing custom tools

The agent should:

- Initialize HfApiModel from configuration.
- Register all available tools.
- Load the system prompt from prompts.py.
- Allow additional authorized imports:
  requests
  bs4
  pandas
  math
  datetime

Configure CodeAgent with:
- max_steps=20
- verbosity_level=1

Expose:

class ShenovaAgent:
    def __init__(self):
        ...

    def __call__(self, question: str) -> str:
        ...

The __call__ method should:
1. Execute the CodeAgent.
2. Catch exceptions gracefully.
3. Clean the final answer using clean_answer().
4. Return only the final answer string.

Do not generate any UI.
Do not modify app.py yet.
Use clean, modular Python with type hints and docstrings.