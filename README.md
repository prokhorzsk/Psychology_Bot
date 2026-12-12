# Anxiety Support Bot (CBT-based)

A Telegram assistant that helps people cope with anxiety using techniques from cognitive behavioural therapy (CBT). It combines an LLM companion with structured self-help tools: an emotion tracker, guided exercises, progress charts and PDF guides. Access is sold as a subscription via YooKassa.

Try it: [@IAmCalm_Bot](https://t.me/IAmCalm_Bot)

![Bot screenshot](image.png)

## Features

**Emotion tracker**
- Log emotions with intensity before and after an exercise
- Analyse negative thoughts and detect cognitive distortions
- Daily check-in: mood, energy, anxiety and sleep
- LLM extracts structured data from free-form messages

**CBT techniques**
- Breathing: 4-7-8, box breathing
- Grounding: 5-4-3-2-1, describing the surroundings
- Progressive muscle relaxation, mindfulness
- Cognitive techniques: thought stopping, challenging negative beliefs

**Progress visualisation** (matplotlib)
- Mood chart with trend and average, anxiety dynamics with comfort zones
- Effectiveness of techniques, weekly summaries

**Product mechanics**
- Paid subscription (1 or 3 months) via YooKassa with automatic access check
- Delayed onboarding messages (10 min, 2 h, 5 h, 24 h) and reminders
- Personal memory: conversation history and user profile are used in prompts

## Tech stack

Python 3.12, aiogram 3, OpenAI API, PostgreSQL + SQLAlchemy (async, asyncpg), matplotlib, scikit-learn, ReportLab, YooKassa SDK, Docker Compose.

## Run locally

The bot needs PostgreSQL; the easiest way is Docker Compose:

```bash
git clone https://github.com/prokhorzsk/Psychology_bot.git
cd Psychology_bot
cp .env.example .env               # set BOT_TOKEN and OPENAI_API_KEY
docker compose up -d --build
```

Without Docker for the bot itself:

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d db            # or point DB_URL to your own PostgreSQL
python bot.py
```

Tables are created automatically on start. Payment buttons work only when YooKassa credentials are set. The PDF guide for subscribers is not included in the repository — put your own file at `materials/main_guide.pdf` (or set `MAIN_GUIDE_PDF`).

## Security

- **Anti-flood middleware** (`throttling.py`): per-user rate limit for messages and buttons and a 3,000-character cap on texts sent to the LLM — protects the OpenAI budget from spam and scripted abuse
- **Paid access** is enforced by a server-side `PaidOnly` filter; payments are created and verified through the YooKassa API, not trusted from the client
- **Secrets** (bot token, OpenAI and YooKassa keys, DB URL) come only from environment variables; `.env` is excluded from git and from the Docker image
- **Parameterized SQL** via SQLAlchemy ORM
- Tests: `pytest tests/`

## Configuration

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Bot token from [@BotFather](https://t.me/BotFather) |
| `OPENAI_API_KEY` | OpenAI API key |
| `DB_URL` | SQLAlchemy async URL of PostgreSQL |
| `YOOKASSA_SHOP_ID`, `YOOKASSA_SECRET_KEY` | YooKassa credentials (optional) |
| `RECEIPT_EMAIL` | E-mail for fiscal receipts |
| `MAIN_GUIDE_PDF` | Path to the PDF guide |

## Project structure

```
bot.py                   # handlers, onboarding, subscriptions, entry point
config.py                # settings from .env
prompt.txt               # system prompt of the assistant
prompt_processor.py      # prompt loading and templating
user_memory*.py          # conversation memory and user profile
cbt_techniques.py        # CBT exercises
progress_visualizer.py   # charts
yookassa_payment.py      # payment creation and status check
db_start.py, db_models.py, db_utils.py, create_db.py   # PostgreSQL layer
yookassa_webhook.py      # payment status helper
test_prompt_processor.py # tests
```

## License

Source-available for portfolio review — see [LICENSE.md](LICENSE.md).
