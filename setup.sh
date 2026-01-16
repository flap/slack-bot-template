#!/bin/bash
set -e

echo "🔧 Setting up Slack Bot with Bedrock AgentCore..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required"
    exit 1
fi

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Check for .env file
if [ ! -f .env ]; then
    cp .env.example .env
    echo "📝 Created .env file - please fill in your credentials"
    echo ""
    echo "Required Slack setup:"
    echo "1. Go to https://api.slack.com/apps and create a new app"
    echo "2. Enable Socket Mode (Settings > Socket Mode)"
    echo "3. Add Bot Token Scopes:  "
    echo "4. Enable Events: app_mention, message.im"
    echo "5. Install app to workspace"
    echo "6. Copy tokens to .env file"
    exit 0
fi

# Load environment
export $(grep -v '^#' .env | xargs)

# Verify AWS credentials
if ! aws sts get-caller-identity &> /dev/null; then
    echo "❌ AWS credentials not configured"
    exit 1
fi

echo "✅ Setup complete! Run: source .venv/bin/activate && python slack_bot.py"
