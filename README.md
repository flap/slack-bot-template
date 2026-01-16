# Slack Bot with Bedrock AgentCore

A Slack chatbot that uses Amazon Bedrock AgentCore with Amazon Nova 2 Lite model.

## Features

- Responds to @mentions in channels
- Handles direct messages
- Configurable user permissions
- Token usage metrics on each response
- Deployable to AWS via AgentCore Runtime

## Quick Start

```bash
# Run setup
./setup.sh

# Fill in .env with your credentials

# Start the bot
source .venv/bin/activate
python slack_bot.py
```

## Slack App Setup

1. Go to [Slack API](https://api.slack.com/apps) → Create New App → From scratch
2. **Socket Mode**: Settings → Socket Mode → Enable → Generate App Token (save as `SLACK_APP_TOKEN`)
3. **Bot Scopes**: OAuth & Permissions → Bot Token Scopes → Add:
   - `app_mentions:read`
   - `chat:write`
   - `im:history`
   - `im:read`
4. **Events**: Event Subscriptions → Enable → Subscribe to bot events:
   - `app_mention`
   - `message.im`
5. **Install**: Install App → Install to Workspace → Copy Bot Token (save as `SLACK_BOT_TOKEN`)
6. **Signing Secret**: Basic Information → App Credentials → Copy (save as `SLACK_SIGNING_SECRET`)

## AWS Setup

1. Configure AWS credentials: `aws configure`
2. Enable Amazon Nova 2 Lite model access in [Bedrock Console](https://console.aws.amazon.com/bedrock/)
3. Required IAM permissions:
   - `bedrock:InvokeModel`

## Configuration

| Variable | Description |
|----------|-------------|
| `SLACK_BOT_TOKEN` | Bot OAuth token (xoxb-...) |
| `SLACK_APP_TOKEN` | App-level token for Socket Mode (xapp-...) |
| `SLACK_SIGNING_SECRET` | Request signing secret |
| `AWS_REGION` | AWS region (default: us-east-1) |
| `BEDROCK_MODEL_ID` | Model ID (default: amazon.nova-2-lite-v1:0) |
| `ALLOWED_USERS` | Comma-separated Slack user IDs (empty = all allowed) |

## Deploy to AgentCore Runtime

```bash
# Install toolkit
pip install bedrock-agentcore-starter-toolkit

# Configure
agentcore configure -e agentcore_app.py --disable-memory

# Deploy
agentcore deploy

# Test
agentcore invoke '{"prompt": "Hello!"}'
```

## Files

- `slack_bot.py` - Main Slack bot (Socket Mode)
- `bedrock_agent.py` - Bedrock Nova Lite integration
- `agentcore_app.py` - AgentCore Runtime entrypoint
- `config.py` - Configuration from environment
- `setup.sh` - Automated setup script
