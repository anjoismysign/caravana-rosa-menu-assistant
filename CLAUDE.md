# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

Telegram bot for **La Caravana Rosa**, a Costa Rican food truck. The bot lets the (non-technical) owner manage a digital menu via chat: she describes an announcement, the AI drafts it, she confirms, and the bot publishes it to a GitHub Gist that the menu HTML reads from.

## Commands

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

```bash
# Install dependencies
uv sync

# Run the bot
uv run python main.py

# Run with an activated venv
source .venv/bin/activate
python main.py
```

The bot is designed to run as a `systemd` service in production (see `caravana-bot.service`). Note: the service file references `bot.py` but the actual entry point is `main.py`.

## Environment variables

Copy `.env.example` to `.env` and fill in all values — all are required at startup (`config.py` uses `os.environ[...]`, so missing vars raise `KeyError` immediately):

| Variable | Description |
|---|---|
| `TELEGRAM_TOKEN` | Bot token from BotFather |
| `ALLOWED_USER_IDS` | Comma-separated Telegram user IDs allowed to use the bot |
| `ANTHROPIC_BASE_URL` | Anthropic API base URL |
| `ANTHROPIC_API_KEY` | Anthropic API key |
| `ANTHROPIC_MODEL` | Model ID (e.g. `claude-sonnet-4-6`) |
| `GITHUB_TOKEN` | GitHub PAT with `gist` scope |
| `GIST_ID` | ID of the target GitHub Gist |
| `GIST_FILENAME` | Filename inside the Gist (e.g. `gistfile1.txt`) |

## Architecture

```
main.py       — Telegram bot setup, message routing, per-user conversation state
agent.py      — Claude API calls, tool-use loop, system prompt construction
gist.py       — GitHub Gist read/write via httpx
config.py     — Environment variable loading
ANUNCIOS.md   — System prompt context: business rules, JSON schema, tone guide for the LLM
```

**Data flow:** user message → `main.py` handler → `agent.responder()` → Claude API with `actualizar_gist` tool → if tool called, `gist.actualizar_gist()` patches the GitHub Gist → second Claude call produces the confirmation message sent back to Telegram.

**Conversation state** is held in-memory in `main.py` (`conversaciones: dict[int, list]`). Each user gets their own message history. History is cleared after a successful Gist update or on `/reset`/`/nuevo`.

**System prompt** is built once at startup (`construir_system_prompt()` in `agent.py`) and reused for all conversations. It injects the current date (Spanish), the full content of `ANUNCIOS.md`, and the current Gist JSON. To pick up Gist changes without restarting, the system prompt would need to be rebuilt — it is currently static per process lifetime.

## Announcement JSON schema

The Gist file contains a JSON object with two optional arrays: `anuncios` (text banners) and `menus_especiales` (special menu cards). Each entry uses either a single `fecha` or a `desde`/`hasta` date range (ISO 8601). `menus_especiales` supports an optional `anunciar_desde` for teaser display before the event day. Full schema and examples are in `ANUNCIOS.md`.
