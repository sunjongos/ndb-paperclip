import os
import uuid
import hmac
import hashlib
import datetime
import requests
from dotenv import load_dotenv

# Load .env from CRM directory
dotenv_path = r"C:\Users\USER\OneDrive\바탕 화면\CRM\.env"
load_dotenv(dotenv_path)

API_KEY = os.getenv("SOLAPI_API_KEY")
API_SECRET = os.getenv("SOLAPI_API_SECRET")
SENDER_NO = "01062095699" # 병원 발신 번호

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

def send_precall_sms(target_phone):
    if not API_KEY or API_KEY == 'your_solapi_api_key_here':
        print("⚠️ Solapi API 키가 아직 설정되지 않았습니다! (MOCK 모드 발송)")
        return
        
    # VAPI 용 국제전화 포맷(+8210...)을 로컬 포맷(010...)으로 변환
    clean_number = target_phone.replace("-", "").replace(" ", "")
    if clean_number.startswith("+82"):
        clean_number = "0" + clean_number[3:]
        
    url = "https://api.solapi.com/messages/v4/send"
    
    # 문자는 따뜻하고 예쁜 이모티콘을 듬뿍 넣어 발송!
    MSG_TEXT = "[남양주백병원 AI센터]\n안녕하세요! 잠시 후 세라 팀장의 안내 전화가 발신될 예정입니다. 🌟\n해외 번호(혹은 070)로 전화가 오더라도, 백병원의 AI 전화이니 보이스피싱 걱정 마시고 안심하고 받아주세요! 💖😊"
    
    data = {
        "message": {
            "to": clean_number,
            "from": SENDER_NO,
            "text": MSG_TEXT
        }
    }
    
    print(f"💌 [Solapi] 사전 안심 문자(SMS) 발송 시도중... (To: {clean_number})")
    response = requests.post(url, headers=get_solapi_headers(), json=data)
    
    if response.status_code == 200:
        print("✅ [Solapi] 안심 문자 발송 성공!")
    else:
        res_data = response.json()
        print(f"❌ [Solapi 에러]: {res_data}")

if __name__ == "__main__":
    # Test execution
    import sys
    if len(sys.argv) > 1:
        send_precall_sms(sys.argv[1])
    else:
        print("사용법: python solapi_helper.py [전화번호]")
