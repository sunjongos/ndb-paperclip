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

TARGET_NAME = "조진현 수술실 팀장"

MSG_TEXT = """💌 [남양주백병원장 발신]
조진현 수술실 팀장님, 안녕하십니까. 병원장 최선종입니다. 
(빛나는 팀장님의 헌신에 깊이 감사드리며, 병원 AI 세라 팀장을 통해 문자를 보냅니다 ✨)

그동안 남양주 백병원 수술실 팀장으로서 병원과 환자분들을 위해 밤낮없이 애써주시고, 
묵묵히 자리를 지키며 보여주신 눈물겨운 헌신과 노력에 가슴 깊이 참 많이 감사드립니다. 💖

수술실이라는 가장 치열한 현장에서 팀장님이 흘리신 그 뜨거운 땀방울 하나하나가 
지금의 백병원을 든든하게 지켜주는 가장 큰 힘이자 버팀목이 되었습니다. 🏥💪

때로는 힘들고 지치는 순간도 많으셨겠지만, 흔들림 없이 수술실을 이끌어주신 
팀장님의 헌신과 리더십을 저는 결코 잊지 않겠습니다. 🌟
팀장님의 거룩한 노고에 제 모든 진심을 다해 깊은 존경을 표합니다. 🙇‍♂️

앞으로도 지금처럼 늘 든든하게 함께 나아갈 수 있기를 간절히 바랍니다. 🤝
모쪼록 건강 잘 챙기시고요, 정말 고맙고.. 사랑합니다 팀장님. ❤️🌻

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
    print(f"📡 [Solapi] '{TARGET_NAME}'님에게 감동의 감사 문자 전송 시도중...")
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
        print("사용법: python run_jojinhyun_sms.py [전화번호]")
        sys.exit(1)
    target_phone = sys.argv[1]
    send_sms(target_phone)
