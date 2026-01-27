# Slack Bot PoC

Minimal proof-of-concept demonstrating a Slack bot that integrates with an external API via webhooks. Two separate services communicate over HTTP with HMAC-SHA256 webhook signatures and Bearer token authentication.

## Overview

This project consists of two services:
- **Slack Bot** - Socket Mode bot with FastAPI webhook server (port 3000)
- **External API** - FastAPI service with Swagger UI (port 8000)

```mermaid
sequenceDiagram
    participant User
    participant Slack
    participant Bot as Slack Bot<br/>Port 3000
    participant API as External API<br/>Port 8000
    
    Note over User,API: Scenario 1: Generate Report
    User->>Slack: @mention "generate report"
    Slack->>Bot: app_mention event (Socket Mode)
    Bot->>Slack: Acknowledgement message
    Bot->>API: POST /api/report (Bearer Token)
    API->>Bot: Report data (JSON)
    Bot->>Slack: Block Kit message with report
    Slack->>User: Display formatted report
    
    Note over User,API: Scenario 2: Alert Webhook
    User->>API: POST /api/alert (Swagger UI)
    API->>Bot: Webhook POST (HMAC-SHA256 signature)
    Bot->>Bot: Verify signature & timestamp
    Bot->>Slack: Block Kit alert message
    Slack->>User: Display alert
```

## Scenarios

### Scenario 1: Generate Report

User @mentions the bot in Slack with "generate report" keyword. The bot acknowledges the request, calls the external API with Bearer token authentication, and posts a formatted Block Kit message containing the report summary with a download button.

### Scenario 2: Alert Webhook

User triggers an alert from the Swagger UI. The external API sends an HMAC-SHA256 signed webhook to the bot's HTTP endpoint. The bot verifies the signature and timestamp (replay protection), then posts a formatted alert message to the configured Slack channel with severity indicators.

## Installation

### Prerequisites

- Python 3.8 or higher
- `uv` package manager ([installation guide](https://github.com/astral-sh/uv))
- Slack workspace with admin access

### Steps

1. **Create and activate virtual environment:**

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies:**

```bash
uv pip install -r requirements.txt
```

3. **Configure environment variables:**

```bash
cp .env.example .env
```

Edit `.env` and fill in your Slack tokens and other configuration values (see next section for obtaining tokens).

## Slack App Setup

Follow these steps to create and configure your Slack app:

### 1. Create a New Slack App

1. Go to [https://api.slack.com/apps](https://api.slack.com/apps)
2. Click **"Create New App"**
3. Select **"From scratch"**
4. Enter an app name (e.g., "Report Bot POC")
5. Choose your workspace
6. Click **"Create App"**

### 2. Enable Socket Mode

1. In the left sidebar, go to **"Socket Mode"**
2. Toggle **"Enable Socket Mode"** to ON
3. Enter a token name (e.g., "WebSocket Token")
4. Click **"Generate"**
5. **Copy the App-Level Token** (starts with `xapp-`) and save it for your `.env` file as `SLACK_APP_TOKEN`

### 3. Configure OAuth & Permissions

1. In the left sidebar, go to **"OAuth & Permissions"**
2. Scroll down to **"Scopes"** → **"Bot Token Scopes"**
3. Click **"Add an OAuth Scope"** and add:
   - `app_mentions:read` - Listen for @mentions
   - `chat:write` - Post messages to channels
4. Scroll to the top and click **"Install to Workspace"**
5. Click **"Allow"** to authorize the bot
6. **Copy the Bot User OAuth Token** (starts with `xoxb-`) and save it for your `.env` file as `SLACK_BOT_TOKEN`

### 4. Subscribe to Bot Events

1. In the left sidebar, go to **"Event Subscriptions"**
2. Toggle **"Enable Events"** to ON
3. Scroll down to **"Subscribe to bot events"**
4. Click **"Add Bot User Event"**
5. Add the event: `app_mention`
6. Click **"Save Changes"**

### 5. Get Your Channel ID

1. Open Slack in your browser or desktop app
2. Navigate to the channel where you want the bot to post alerts
3. Click the channel name at the top
4. Scroll down in the modal - the Channel ID is at the bottom (e.g., `C1234567890`)
5. Copy the Channel ID and save it for your `.env` file as `SLACK_CHANNEL_ID`

### 6. Update `.env` File

Open your `.env` file and update these values:

```
SLACK_BOT_TOKEN=xoxb-your-bot-token-here
SLACK_APP_TOKEN=xapp-your-app-token-here
SLACK_CHANNEL_ID=C1234567890
```

The other values (`WEBHOOK_SECRET`, `API_AUTH_TOKEN`) can use the generated defaults in `.env.example` for local testing.

## Running the Application

Start both services in separate terminal windows:

### Terminal 1: Start External API

```bash
cd external-api
python -m external_api.main
```

The API will start on port 8000. Swagger UI is available at [http://localhost:8000/docs](http://localhost:8000/docs)

### Terminal 2: Start Slack Bot

```bash
cd slack-bot
python -m slack_bot.main
```

The bot will connect via Socket Mode and start the webhook server on port 3000.

### Testing

**Test Scenario 1 (Generate Report):**
1. Open your Slack workspace
2. Go to the channel where your bot is installed
3. @mention the bot with "generate report" (e.g., `@Report Bot generate report`)
4. The bot should acknowledge and post a formatted report message

**Test Scenario 2 (Alert Webhook):**
1. Open Swagger UI at [http://localhost:8000/docs](http://localhost:8000/docs)
2. Expand **`POST /api/alert`**
3. Click **"Try it out"**
4. Enter alert data:
   ```json
   {
     "severity": "critical",
     "title": "System Alert",
     "description": "This is a test alert from Swagger UI"
   }
   ```
5. Click **"Execute"**
6. Check your Slack channel for the alert message

## To-Do List

The following items are out of scope for this proof-of-concept but should be considered for production:

- Replace Bearer token placeholder with proper OAuth2 flow
- Add unit/integration tests
- Containerize with Docker Compose
- Add rate limiting
- Persistent report storage

## License

MIT
