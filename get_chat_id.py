import requests
import os
from dotenv import load_dotenv

def get_chat_id():
    # .env 파일에서 토큰 로드
    load_dotenv()
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        print("Error: TELEGRAM_BOT_TOKEN not found in .env")
        return

    url = f"https://api.telegram.org/bot{token}/getUpdates"
    try:
        response = requests.get(url).json()
        if response.get("ok"):
            results = response.get("result", [])
            if not results:
                print("Error: No messages found. Please send 'Hello' to the bot first.")
                return
            
            # 가장 최근 메시지의 chat_id 가져오기
            chat_id = results[-1]["message"]["chat"]["id"]
            print(f"CHAT_ID_FOUND:{chat_id}")
            
            # .env에 저장 (기존에 있으면 덮어쓰고, 없으면 추가)
            with open('.env', 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            with open('.env', 'w', encoding='utf-8') as f:
                found = False
                for line in lines:
                    if line.startswith("TELEGRAM_CHAT_ID="):
                        f.write(f"TELEGRAM_CHAT_ID={chat_id}\n")
                        found = True
                    else:
                        f.write(line)
                if not found:
                    f.write(f"TELEGRAM_CHAT_ID={chat_id}\n")
            print("Successfully appended TELEGRAM_CHAT_ID to .env")
        else:
            print(f"Error fetching updates: {response}")
    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    get_chat_id()
