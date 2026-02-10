# Foundation Quote Bot

A Slack bot that posts random quotes from Isaac Asimov's *Foundation* when
mentioned. Tag `@foundation-quote` in any channel and it replies with a quote.

## Setup

### 1. Create a Slack App

1. Go to https://api.slack.com/apps and click **Create New App** → **From scratch**
2. Name it `foundation-quote` and pick your workspace

### 2. Enable Socket Mode

1. Go to **Settings → Socket Mode** and toggle it on
2. Create an app-level token with the `connections:write` scope — this is your `SLACK_APP_TOKEN` (starts with `xapp-`)

### 3. Configure Bot Permissions

Go to **OAuth & Permissions → Scopes → Bot Token Scopes** and add:

- `app_mentions:read`
- `chat:write`

### 4. Subscribe to Events

Go to **Event Subscriptions**, toggle on, and under **Subscribe to bot events** add:

- `app_mention`

### 5. Install the App

Go to **Install App** and install to your workspace. Copy the **Bot User OAuth Token** — this is your `SLACK_BOT_TOKEN` (starts with `xoxb-`).

### 6. Run the Bot

```bash
cp .env.example .env
# Fill in your tokens in .env

pip install -r requirements.txt
source .env
python app.py
```

## Usage

Invite the bot to a channel, then mention it:

```
@foundation-quote
```

It will reply with a random quote from Foundation.

## Quotes

The bot includes 25 quotes from characters like Salvor Hardin, Hari Seldon,
Hober Mallow, and passages from the Encyclopedia Galactica. Edit `quotes.py`
to add or remove quotes.
