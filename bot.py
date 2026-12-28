
import os
import time
import requests

TOKEN = os.getenv("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text):
    requests.post(
        API + "sendMessage",
        data={"chat_id": chat_id, "text": text}
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    offset = 0

    while True:
        try:
            response = requests.get(
                API + "getUpdates",
                params={"offset": offset, "timeout": 30},
                timeout=35
            ).json()

            for update in response.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})

                if not message:
                    continue

                chat_id = message["chat"]["id"]
                text = message.get("text", "")

                if text == "/start":
                    send_message(
                        chat_id,
                        "Welcome! Telegram Paid Media Bot is running."
                    )

                elif text == "/help":
                    send_message(
                        chat_id,
                        "Paid Photo and Video service is being prepared."
                    )

        except Exception as error:
            print("Error:", error)
            time.sleep(5)

if __name__ == "__main__":
    main()
  
