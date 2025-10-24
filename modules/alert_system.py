from slack_sdk import WebClient
import json

with open("config.json") as f:
    config = json.load(f)

SLACK_TOKEN = config.get("SLACK_BOT_TOKEN")
SLACK_CHANNEL = config.get("SLACK_CHANNEL", "#alerts")

def send_alert(message):
    if not SLACK_TOKEN:
        print("Slack token not set, skipping alert")
        return
    client = WebClient(token=SLACK_TOKEN)
    client.chat_postMessage(channel=SLACK_CHANNEL, text=message)
