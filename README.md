# Visa Bulletin Tracker

A lightweight service that polls the US State Department's visa bulletin page every 15 minutes and sends a Telegram notification when a new bulletin is posted.

Designed to run on a Raspberry Pi via Docker Compose.

## Prerequisites

- Raspberry Pi with Docker and Docker Compose installed
- A Telegram bot token (create one via [@BotFather](https://t.me/BotFather))
- Your Telegram chat ID (send a message to your bot, then check `https://api.telegram.org/bot<TOKEN>/getUpdates` to find it)

### Installing Docker on Raspberry Pi

```bash
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
# Log out and back in for the group change to take effect
```

## Setup

1. Clone the repository:

```bash
git clone https://github.com/giordan12/visa-bulletin-tracker.git
cd visa-bulletin-tracker
```

2. Create your `.env` file from the example:

```bash
cp .env.example .env
```

3. Edit `.env` with your Telegram credentials:

```
TELEGRAM_BOT_TOKEN=123456789:ABCdefGhIjKlMnOpQrStUvWxYz
TELEGRAM_CHAT_ID=987654321
```

## Running

```bash
docker compose up --build -d
```

The service will:
- Start polling the State Department's visa bulletin page every 15 minutes
- On the first run, save the current bulletin without sending a notification
- Send a Telegram message whenever a new bulletin is detected
- Persist state across restarts via the `data/` volume

### View logs

```bash
docker compose logs -f
```

### Stop the service

```bash
docker compose down
```

## Configuration

All configuration is via environment variables in `.env`:

| Variable | Default | Description |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | *(required)* | Bot token from @BotFather |
| `TELEGRAM_CHAT_ID` | *(required)* | Your Telegram chat ID |
| `CHECK_INTERVAL` | `900` | Polling interval in seconds (default: 15 min) |
| `BULLETIN_URL` | State Dept URL | Override the visa bulletin page URL |
| `STATE_FILE` | `/app/data/state.json` | Path to state file inside the container |
