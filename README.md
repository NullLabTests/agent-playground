# Agent Playground — Week 1: Foundation

Part of a 30-day public plan to build agent tooling in public.
Goal for Week 1: get fluent with current agent frameworks and make
first open-source contributions.

## What's here

- `demo_agent.py` — a smolagents CodeAgent that solves a coding task
  end-to-end: writes code, writes tests, runs pytest, and iterates
  until tests pass. This is the "edit + verify" loop pattern.

## How to run

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python smolagents litellm pytest
set -a && . ./.env && set +a
.venv/bin/python demo_agent.py
```

Requires a `GEMINI_API_KEY` (free tier) in `.env`:

```
GEMINI_API_KEY=your_key_here
```

## Stack

- [smolagents](https://github.com/huggingface/smolagents) — HF agent framework
- [litellm](https://github.com/BerriAI/litellm) — unified LLM API client
- [langgraph](https://github.com/langchain-ai/langgraph) — to be explored

## Roadmap

- [x] Day 1: end-to-end coding agent with verification
- [ ] Days 3–5: first open-source contribution (smolagents / langgraph)
- [ ] Days 6–7: public evaluation harness repo
