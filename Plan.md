🚀 Milestone 1 — Project Setup
Step 1. Create the Project

Create a folder:

shenova-ai/

Open it in VS Code.

Step 2. Create the Folder Structure
shenova-ai/
│
├── app.py                  # Entry point
├── agent.py               # Builds the AI agent
├── tools.py               # Custom tools
├── prompts.py             # System prompts
├── config.py              # Config & environment variables
├── utils.py               # Helper functions
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── assets/
│   └── logo.png           # We'll create later
│
├── data/
│
├── logs/
│
└── tests/

This is the structure I'd expect from a professional Python project.

Step 3. Create a Virtual Environment
Windows
python -m venv .venv

Activate it:

.venv\Scripts\activate
macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
Step 4. Create requirements.txt

We'll start with the essentials:

smolagents
gradio
huggingface_hub
duckduckgo-search
requests
beautifulsoup4
pandas
numpy
PyPDF2
openpyxl
pillow
python-dotenv

Note: We'll only add transformers and torch if we actually need them. If we're using Hugging Face Inference Providers (recommended), we can avoid downloading large models locally.

Step 5. Create .gitignore
# Virtual Environment
.venv/

# Python
__pycache__/
*.py[cod]
*.pyo

# Environment
.env

# Logs
logs/

# VS Code
.vscode/

# macOS
.DS_Store
Step 6. Create .env.example
HF_TOKEN=your_huggingface_token_here

Later, you'll create a real .env file that is not committed to Git.

Step 7. Create app.py
"""
Shenova AI
Entry point for the application.
"""

from datetime import datetime


def main() -> None:
    print("=" * 60)
    print("🚀 Welcome to Shenova AI")
    print("Reason. Retrieve. Resolve.")
    print("=" * 60)
    print(f"Started at: {datetime.now()}")
    print("\nShenova AI is ready for development.")


if __name__ == "__main__":
    main()

Run it:

python app.py

Expected output:

============================================================
🚀 Welcome to Shenova AI
Reason. Retrieve. Resolve.
============================================================
Started at: 2026-07-19 06:12:34.123456

Shenova AI is ready for development.
Step 8. Initialize Git
git init
git add .
git commit -m "Initial setup for Shenova AI"
Step 9. Create the Hugging Face Space

Since this project is for the course, I'd recommend creating the Space now.

Space name: shenova-ai
SDK: Gradio
Visibility: Public (required for leaderboard verification)

We'll connect the code to the Space once the agent is working.

🎯 Milestone 1 Checklist
 Project folder created
 Virtual environment created
 Dependencies installed
 app.py runs successfully
 Git initialized
 Hugging Face Space created
One improvement to our plan

Rather than writing everything from scratch, we'll reuse the official Hugging Face template where it makes sense (especially for the GAIA API integration) and improve it with our own architecture and tools. That keeps us aligned with the course expectations while making Shenova AI genuinely stronger.

Once you've finished this milestone, we'll move to Milestone 2: Building the tools, where we'll implement:

Web Search
Python execution
Document reader
URL reader

These are the capabilities that will have the biggest impact on your GAIA score.