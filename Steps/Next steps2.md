Implement the core agent for the Shenova AI project.

Context:
- This is an autonomous AI agent built for the Hugging Face Agents Course GAIA benchmark.
- The project is modular and production-oriented.
- Do not modify app.py or any existing tools.
- Only create and implement shenova/agent.py.

Requirements:

1. Create a class named `ShenovaAgent`.

2. The class should:
   - Initialize the language model from configuration (config.py).
   - Load the system prompt from prompts.py.
   - Register all available tools from the `shenova.tools` package.
   - Initialize the existing Memory class.
   - Use the existing clean_answer() function before returning the final result.

3. Expose the following public methods:

```python
class ShenovaAgent:
    def __init__(self):
        ...

    def solve(self, question: str, attached_files: list | None = None) -> str:
        ...