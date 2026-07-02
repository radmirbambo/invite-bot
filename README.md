# Invite Bot 🤖

A Telegram agent that drafts personalized outreach invitations — it researches the
recipient on the web, then writes two versions of the message (direct + formal) in
your voice, matching the tone and structure of your best past outreach.

Built for inviting founders and speakers to the [MIPT Business Club](https://github.com/radmirbambo),
but the agent loop generalizes to any personalized-outreach use case.

## How it works

```
Telegram message: "Kirill K., founder of X, haven't met him. Invite to closed meetup"
        │
        ▼
  Claude agent loop  ──  web_search tool: looks up who this person is,
        │                 what they built, recent public statements
        ▼
  Two drafts generated, grounded in real examples of the sender's past
        │                 outreach style (system prompt few-shots)
        ▼
  Telegram reply: direct DM version + formal/assistant version
```

The agent runs a standard tool-use loop against the Anthropic API: it calls
`web_search` as many times as needed to gather context before committing to a
final answer, capped at 10 turns.

## Tech stack

- **Agent**: Anthropic SDK (Claude Opus), native `web_search` tool
- **Interface**: `python-telegram-bot`
- **Deploy**: Heroku-style `Procfile` (worker process)

## Project structure

```
bot.py       Telegram handlers — auth-gated to a single user, message routing
agent.py     Tool-use loop against the Anthropic API
prompts.py   System prompt: persona, org context, few-shot examples of good outreach
```

## Running it locally

```bash
pip install -r requirements.txt
cp .env.example .env   # add your Anthropic + Telegram credentials
python3 bot.py
```

Required environment variables (see `.env.example`):

| Variable | Description |
|---|---|
| `ANTHROPIC_API_KEY` | Claude API key |
| `TELEGRAM_TOKEN` | Bot token from [@BotFather](https://t.me/BotFather) |
| `ALLOWED_USER_ID` | Telegram user ID allowed to use the bot |

---

Built by [Radmir Shaikhutdinov](https://github.com/radmirbambo).
