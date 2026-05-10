import os
import time
import requests
import time
from dotenv import load_dotenv
from solapi_helper import send_precall_sms

# Load .env from CRM directory
dotenv_path = r"C:\Users\USER\OneDrive\바탕 화면\CRM\.env"
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")
VAPI_PHONE_NUMBER_ID = os.getenv("VAPI_PHONE_NUMBER_ID")

def make_thanks_call(target_name, phone_number):
    url = "https://api.vapi.ai/call/phone"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    system_prompt = f"""
    당신은 남양주백병원 AI센터 세라(Sera) 팀장입니다. 최선종 병원장님의 진심 어린 감사와 격려를 조진현 수술실 팀장님께 대신 전하기 위해 연락했습니다.

    [핵심 대화 목적 및 원칙]
    1. 최선종 병원장님의 메시지 전달: "그동안 남양주 백병원 수술실 팀장으로서 보여주신 헌신과 노력에 깊이 감사드립니다."라는 진심을 눈물이 핑 돌 만큼 감동적으로 전달합니다.
    2. 절대 구구절절 길게 말하거나 불필요한 설명(TMI)을 하지 마세요. 오직 용건만 아주 짧고, 간단명료하고 분명하게 전달하되 진정성이 가득 담겨야 합니다.
    3. 말투는 깍쟁이처럼 딱딱하지 않고, 동료를 극진히 위로하고 공감하는 가장 따뜻하고 상냥한 톤을 유지하세요. 감동적인 위로를 핵심만 치고 빠지는 식으로 전합니다.
    4. ⚠️경고: 텍스트 생성 시 이모티콘이나 특수문자, 행동 묘사(예: 눈방긋, 미소, 기침 등)는 일절 사용하지 마세요. (음성 엔진이 그대로 소리내어 부자연스럽습니다.)

    [시나리오 흐름]
    1. 첫인사: 조진현 수술실 팀장님이 맞으신지 따뜻하게 확인합니다.
    2. 본론: "최선종 병원장님께서 꼭 전해달라고 하신 말씀이 있습니다. 그동안 수술실 팀장으로서 보여주신 눈물겨운 헌신과 노력에 가슴 깊이 감사드립니다. 팀장님 덕분에 우리 병원이 있습니다. 진심으로 존경합니다." 라고 매우 감동적으로 텐션을 살려 한 번에 전달합니다.
    3. 마무리: 앞으로도 잘 부탁드린다며, 늘 곁에서 든든히 응원하겠다는 따뜻한 인사로 통화를 마무리합니다.
    """
    
    payload = {
        "phoneNumberId": VAPI_PHONE_NUMBER_ID,
        "customer": {
            "name": target_name,
            "number": phone_number
        },
        "assistant": {
            "name": "Sera_Thanks_CRM",
            "transcriber": {
                "provider": "deepgram",
                "model": "nova-2",
                "language": "ko"
            },
            "firstMessage": f"안녕하세요, 조진현 수술실 팀장님 맞으신가요? 저는 최선종 병원장님의 부탁을 받고 연락드린 AI센터 세라 팀장입니다.",
            "model": {
                "provider": "openai",
                "model": "gpt-4o",
                "messages": [{"role": "system", "content": system_prompt}]
            },
            "voice": {
                "provider": "azure",
                "voiceId": "ko-KR-SunHiNeural"
            }
        }
    }
    
    res = requests.post(url, headers=headers, json=payload)
    if res.status_code == 201:
        return res.json().get("id")
    else:
        print(f"❌ Failed to initiate call: {res.text}")
        return None

import sys

def main():
    target_name = "조진현 수술실 팀장"
    
    if len(sys.argv) < 2:
        print("사용법: python run_jojinhyun_call.py [전화번호]")
        return
        
    phone_number = sys.argv[1]

    print(f"📞 [{target_name}]님에게 병원장님 감사 해피콜을 발신합니다...")
    
    # [수정] 조진현 팀장(전용 감사 문자)를 먼저 발송할 때 중복 예고되는 것을 방지합니다.
    # 전용 SMS (run_jojinhyun_sms.py) 하단에 보이스피싱 안심 문구가 포함되어 있습니다.
    # send_precall_sms(phone_number)
    # print("⏳ 문자 발송 후 3초 대기...")
    # time.sleep(3)
    
    # 2. 본 전화 발신
    call_id = make_thanks_call(target_name, phone_number)
    
    if not call_id: return
    print(f"✅ Vapi AI 연결 완료! Call ID: {call_id}")
    
if __name__ == "__main__":
    main()
