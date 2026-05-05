# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
uv run python main.py        # run the agent
uv run pytest                # run all tests
uv run pytest tests/test_agent.py::test_name  # run a single test
uv add <package>             # add a dependency
uv add --dev <package>       # add a dev dependency
```

## Environment

Copy `.env.example` to `.env` and set `ANTHROPIC_API_KEY`. The Anthropic client reads it automatically.

## Architecture

`training_agent/agent.py` — core `Agent` class that owns the agentic loop:
- Sends messages to Claude via the Anthropic SDK
- Handles `tool_use` stop reason by dispatching to `_dispatch_tool` and looping back
- Handles `end_turn` by returning the final text response

`main.py` — entry point; instantiates `Agent` and calls `run()`.

To add tools: define an Anthropic tool schema dict and pass it to `agent.register_tool()`, then override `_dispatch_tool` to handle the tool name and return a result.

## Stack

- Python 3.12, managed by `uv`
- `anthropic` SDK for Claude API calls
- `pytest` + `pytest-asyncio` for testing
