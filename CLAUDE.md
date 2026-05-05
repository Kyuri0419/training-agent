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

`training_agent/tools/` — tool definitions:
- `web_search.py` — Anthropic's built-in web search tool (`web_search_20250305`), executed server-side with no client dispatch needed

`main.py` — entry point; instantiates `Agent`, registers tools, and calls `run()`.

**Adding a custom tool:** define an Anthropic tool schema dict, pass it to `agent.register_tool()`, and handle it in `_dispatch_tool`. Built-in Anthropic tools (like web search) are server-side and don't require `_dispatch_tool` handling.

## Stack

- Python 3.12, managed by `uv`
- `anthropic` SDK for Claude API calls
- `pytest` + `pytest-asyncio` for testing
