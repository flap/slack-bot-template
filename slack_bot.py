import re
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from config import SLACK_BOT_TOKEN, SLACK_APP_TOKEN, SLACK_SIGNING_SECRET, ALLOWED_USERS
from bedrock_agent import invoke_nova

app = App(token=SLACK_BOT_TOKEN, signing_secret=SLACK_SIGNING_SECRET)


def is_user_allowed(user_id: str) -> bool:
    """Check if user is in allowed list (empty list = all allowed)."""
    return not ALLOWED_USERS or user_id in ALLOWED_USERS


@app.event("app_mention")
def handle_mention(event, say):
    """Handle @bot mentions in channels."""
    user_id = event.get("user")
    text = re.sub(r"<@[A-Z0-9]+>", "", event.get("text", "")).strip()
    thread_ts = event.get("thread_ts") or event.get("ts")
    
    if not is_user_allowed(user_id):
        print(f"⚠️ Unauthorized user ID: {user_id}")
        say(text=f"Sorry <@{user_id}>, you don't have permission. Your user ID is: `{user_id}`", thread_ts=thread_ts)
        return
    
    if not text:
        say(text="Please provide a message after mentioning me.", thread_ts=thread_ts)
        return
    
    try:
        result = invoke_nova(text)
        metrics = f"\n\n_Tokens: {result['input_tokens']} in / {result['output_tokens']} out_"
        say(text=result["text"] + metrics, thread_ts=thread_ts)
    except Exception as e:
        say(text=f"Error: {str(e)}", thread_ts=thread_ts)


@app.event("message")
def handle_dm(event, say):
    """Handle direct messages to the bot."""
    if event.get("channel_type") != "im" or event.get("subtype"):
        return
    
    user_id = event.get("user")
    text = event.get("text", "").strip()
    
    if not is_user_allowed(user_id):
        print(f"⚠️ Unauthorized user ID: {user_id}")
        say(text=f"Sorry <@{user_id}>, you don't have permission. Your user ID is: `{user_id}`")
        return
    
    if not text:
        return
    
    try:
        result = invoke_nova(text)
        metrics = f"\n\n_Tokens: {result['input_tokens']} in / {result['output_tokens']} out_"
        say(text=result["text"] + metrics)
    except Exception as e:
        say(text=f"Error: {str(e)}")


if __name__ == "__main__":
    handler = SocketModeHandler(app, SLACK_APP_TOKEN)
    print("⚡ Slack bot started with Bedrock AgentCore (Nova 2 Lite)")
    handler.start()
