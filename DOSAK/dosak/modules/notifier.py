import os
import requests
from dotenv import load_dotenv
load_dotenv()

WEBHOOK_URL=os.getenv("SYSHEALTH_URL")

def send_discord(message: str, *, color: int = 0x00ff00, title: str = "System Health Alert") -> bool:
    if not WEBHOOK_URL:
        print("Webhook URL is not set. Please set the SYSHEALTH_URL environment variable.")
        return False
    payload ={
        "embeds": [
            {
                "title": title,
                "description": message,
                "color": color
            }
        ]
    }

    try:
        response = requests.post(WEBHOOK_URL, json=payload, timeout=5)

        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"Failed to send notification: {e}")
        return False