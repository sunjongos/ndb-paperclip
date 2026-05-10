import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.environ.get('TELEGRAM_BOT_TOKEN')
chat_id = os.environ.get('TELEGRAM_CHAT_ID')

photo_path = r"C:\Users\sunjo\.gemini\antigravity\brain\1bf1ae4f-804f-4db9-a614-6bce3f82aa8d\ndb_paperclip_org_chart_1778379887975.png"

url = f"https://api.telegram.org/bot{token}/sendPhoto"
with open(photo_path, "rb") as f:
    files = {"photo": f}
    data = {
        "chat_id": chat_id, 
        "caption": "📊 *NDB-Paperclip AI Company 조직도*\n\n지휘통제실(LUCA)을 중심으로 구성된 5개 본부, 14명의 최정예 에이전트 라인업입니다.", 
        "parse_mode": "Markdown"
    }
    resp = requests.post(url, data=data, files=files)
    if resp.json().get('ok'):
        print("Successfully sent org chart photo.")
    else:
        print("Error sending photo:", resp.json())
