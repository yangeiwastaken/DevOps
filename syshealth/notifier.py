import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEBHOOK_URL = os.getenv("SYSHEALTH_URL")


def send_discord(message: str, *, color: int = 0x00FF00) -> bool:
    if not WEBHOOK_URL:
        print(
            "Webhook URL is not set. Please set the SYSHEALTH_URL environment variable."
        )
        return False
    print("Debug: sending to url '{WEBHOOL_URL}'")
    payload = {
        "embeds": [
            {
                "title": "System Health Notification",
                "description": message,
                "color": color,
            }
        ]
    }

    try:
        response = requests.post(WEBHOOK_URL, json=payload, timeout=5)

        print(f"DEBUG: Discord responded with {response.status_code}")
        if response.status_code != 204:
            print(f"DEBUG: Error details: {response.text}")

        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"Failed to send notification: {e}")
        return False
