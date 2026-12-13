# Spaced Repetition Bot

A Telegram bot that helps you remember what you learn using **spaced repetition** — the technique based on the Ebbinghaus forgetting curve.

Add a topic you've just studied, and the bot reminds you to review it at growing intervals (1 → 3 → 7 → 14 → 30 days). If you remember it well, the next review comes later; if not, the interval resets so you review it sooner.

> 🚧 **Status: work in progress.** The project is being built in stages — see the [Roadmap](#roadmap).

---

## How it works

1. You add a topic: `/add Python decorators`
2. The bot schedules the first review for the next day.
3. On the review day, the bot sends you a reminder with two buttons: **Remember** / **Forgot**.
4. Based on your answer, the bot calculates the next review date:
   - **Remember** → the interval grows
   - **Forgot** → the interval resets to 1 day

You spend time on what you're forgetting, not on what you already know.

## Commands

| Command  | Description                          | Status     |
|----------|--------------------------------------|------------|
| `/start` | Greeting and short help              | ✅ Done    |
| `/add`   | Add a new topic                      | 🔜 Planned |
| `/list`  | Show all topics and next review date | 🔜 Planned |
| `/today` | Show topics due for review today     | 🔜 Planned |
| `/delete`| Remove a topic                       | 🔜 Planned |

## Tech stack

**Current**
- Python 3
- [aiogram 3](https://docs.aiogram.dev/) — async Telegram Bot framework
- python-dotenv — configuration via environment variables
- APScheduler — scheduled reminders

**Planned**
- SQLite → PostgreSQL + SQLAlchemy + Alembic
- FastAPI backend (the bot becomes a client of the API)
- pytest + GitHub Actions CI
- Docker Compose + deployment to a VPS
- LLM API for generating self-check questions

## Project structure

```
spaced-repetition-bot/
├── bot/
│   ├── __init__.py
│   ├── main.py            # entry point: creates Bot and Dispatcher, starts polling
│   ├── config.py          # loads settings from .env
│   └── handlers/
│       ├── __init__.py
│       └── commands.py    # command handlers (/start, ...)
├── .env.example           # template for environment variables
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting started

### Prerequisites
- Python 3.12+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

### Installation

```bash
# clone the repository
git clone https://github.com/ihiika/spaced-repetition-bot.git
cd spaced-repetition-bot

# create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# install dependencies
pip install -r requirements.txt
```

### Configuration

Copy the example file and add your bot token:

```bash
cp .env.example .env
```

```
BOT_TOKEN=your_telegram_bot_token
```

### Run

From the project root:

```bash
python -m bot.main
```

## Roadmap

- [x] **Stage 0** — Project setup, config, `/start` command
- [ ] **Stage 1** — Core bot on SQLite: `/add`, `/list`, `/today`, review buttons, interval logic, scheduled reminders
- [ ] **Stage 2** — Custom questions per topic, review history, `/stats`
- [ ] **Stage 3** — Migrate to PostgreSQL with SQLAlchemy and Alembic
- [ ] **Stage 4** — FastAPI backend; the bot talks to the API over HTTP
- [ ] **Stage 5** — Tests with pytest
- [ ] **Stage 6** — Docker Compose, VPS deployment, GitHub Actions CI
- [ ] **Stage 7** — AI-generated self-check questions via LLM API

## Author

Artem Pashchenko — [GitHub @ihiika](https://github.com/ihiika)
