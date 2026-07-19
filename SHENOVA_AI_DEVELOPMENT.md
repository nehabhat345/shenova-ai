# Shenova AI Blueprint

## Project Overview

**Project Name:** Shenova AI

**Tagline:** Reason. Retrieve. Resolve.

**Mission**

Shenova AI is an autonomous AI agent designed to help people solve real-world problems through intelligent reasoning, tool use, and reliable information retrieval.

Initially built for the Hugging Face Agents Course GAIA benchmark, Shenova AI is designed to be a reusable, production-quality AI agent rather than a benchmark-specific solution.

---

# Objectives

## Short-Term

- Complete the Hugging Face Agents Course final project.
- Achieve the highest practical score on the GAIA benchmark.
- Deploy publicly on Hugging Face Spaces.

## Long-Term

- Build a portfolio-quality autonomous AI agent.
- Demonstrate agentic reasoning, tool use, and modular architecture.
- Extend the agent with additional capabilities over time.

---

# Architecture Principles

- Modular architecture
- Tool-first reasoning
- Configuration-driven
- Production-quality code
- Clean separation of responsibilities
- Extensible design
- Strong error handling
- Exact-answer formatting for GAIA evaluation

---

# High-Level Architecture

User
    ↓
ShenovaAgent
    ↓
CodeAgent (smolagents)
    ↓
Tool Registry
    ├── Web Search
    ├── Python Executor
    ├── Document Reader
    ├── URL Reader
    └── Future Tools
            ├── OCR
            ├── Browser Automation
            └── Image Analysis
    ↓
Answer Validator
    ↓
GAIA Submission

---

# Project Structure

shenova-ai/
│
├── app.py
├── requirements.txt
├── README.md
│
├── shenova/
│   ├── agent.py
│   ├── config.py
│   ├── prompts.py
│   ├── validator.py
│   ├── memory.py
│   ├── tools/
│   ├── evaluation/
│   └── utils/
│
├── tests/
├── logs/
└── data/

---

# Development Roadmap

## Phase 1

- Project setup
- Configuration
- Prompt
- Memory
- Validator

## Phase 2

- Web Search Tool
- Python Tool
- Document Reader
- URL Reader

## Phase 3

- ShenovaAgent
- Tool Registry
- Model Integration

## Phase 4

- GAIA Client
- Submission
- Benchmarking

## Phase 5

- Retry strategy
- Smarter planning
- OCR
- Performance improvements

---

# Coding Standards

- Python 3.11+
- Type hints
- Docstrings
- Modular code
- No duplicated logic
- Environment variables for secrets
- No hardcoded credentials

---

# Agent Design Rules

The agent must:

- Prefer tools over guessing.
- Use Python for calculations.
- Search when knowledge may be outdated.
- Read provided files before answering.
- Return only the final answer for GAIA tasks.
- Never expose chain-of-thought.
- Validate answers before returning.

---

# Future Features

- OCR
- Image reasoning
- Browser automation
- Memory cache
- Multi-agent collaboration
- Retrieval-Augmented Generation (RAG)
- Streaming responses

---

# Current Status

✅ Project initialized

Next Milestone:
Implement ShenovaAgent using smolagents.

# Architecture Decision Records

## ADR-001: Package-based architecture

Decision:
The canonical implementation lives inside the `shenova` Python package.

Reason:
The root-level files were initial prototypes and created duplicate logic.

The following files should not contain business logic:

- agent.py
- tools.py
- utils.py

All production code belongs inside:

shenova/