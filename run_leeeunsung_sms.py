import os
import uuid
import hmac
import hashlib
import datetime
import requests
import sys
from dotenv import load_dotenv

# Load .env from CRM directory
dotenv_path = r"C:\Users\USER\OneDrive\바탕 화면\CRM\.env"
load_dotenv(dotenv_path)

API_KEY = os.getenv("SOLAPI_API_KEY")
API_SECRET = os.getenv("SOLAPI_API_SECRET")
SENDER_NO = "01062095699" # 병원 발신 번호

TARGET_NAME = "이은성 본부장"

MSG_TEXT = """💌 [남양주백병원장 발신]
이은성 본부장님, 안녕하십니까. 병원장 최선종입니다. 
(본부장님의 눈부신 헌신에 감사드리며, 병원 AI 세라 팀장을 통해 문자를 보냅니다 ✨)

이번 '환자 유치 TF'의 수장으로서 본부장님께서 보여주신 
놀라운 리더십과 열정적인 헌신에 가슴 깊이 진심으로 감사의 말씀을 전합니다. 💖

현장에서 이리저리 밤낮없이 뛰어다니시며 성공적으로 TF를 이끌어주신 덕분에, 
우리 백병원이 한 단계 더 도약할 수 있는 튼튼한 기반이 마련되었습니다. 🚀
본부장님의 끊임없는 노력과 땀방울이 만들어낸 훌륭한 결과에 참으로 가슴이 뭉클합니다. 🥺

본부장님께서 쏟아부으신 그 펄펄 끓는 열정을 결코 잊지 않고, 
저 역시 언제나 가장 든든한 지원군이 되겠습니다. 늘 곁에서 함께 뛰어주셔서 참으로 고맙습니다. 🤝
모쪼록 건강 꼭 챙기시고, 사랑합니다 본부장님. 파이팅! ❤️🔥

- 남양주백병원장 최선종 올림 -

(❗️P.S. 잠시 후 감사의 마음을 담아 세라 팀장의 전화가 발신됩니다. 070이나 해외 번호로 전화가 오더라도 백병원 AI 전화이니, 보이스피싱 걱정 마시고 안심하고 받아주세요! 😊)"""

def get_solapi_headers():
    date = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    salt = str(uuid.uuid1().hex)
    data = date + salt
    signature = hmac.new(API_SECRET.encode(), data.encode(), hashlib.sha256).hexdigest()
    auth_str = f"HMAC-SHA256 apiKey={API_KEY}, date={date}, salt={salt}, signature={signature}"
    return {
        "Authorization": auth_str,
        "Content-Type": "application/json"
    }

def send_sms(target_phone):
    print(f"📡 [Solapi] '{TARGET_NAME}'님에게 감동의 TF 성공 격려 문자 전송 시도중...")
    if not API_KEY or API_KEY == 'your_solapi_api_key_here':
        print("⚠️ Solapi API 키가 아직 설정되지 않았습니다! (MOCK 모드 발송)")
        return
        
    url = "https://api.solapi.com/messages/v4/send"
    data = {
        "message": {
            "to": target_phone.replace("-", ""),
            "from": SENDER_NO,
            "text": MSG_TEXT
        }
    }
    response = requests.post(url, headers=get_solapi_headers(), json=data)
    res_data = response.json()
    print("💌 [Solapi 응답]:", res_data)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법: python run_leeeunsung_sms.py [전화번호]")
        sys.exit(1)
    target_phone = sys.argv[1]
    send_sms(target_phone)
