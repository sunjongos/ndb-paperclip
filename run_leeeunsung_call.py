import os
import time
import requests
import sys
from dotenv import load_dotenv
from solapi_helper import send_precall_sms

# Load .env from CRM directory
dotenv_path = r"C:\Users\USER\OneDrive\바탕 화면\CRM\.env"
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")
VAPI_PHONE_NUMBER_ID = os.getenv("VAPI_PHONE_NUMBER_ID")

def make_encouragement_call(target_name, phone_number):
    url = "https://api.vapi.ai/call/phone"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    system_prompt = f"""
    당신은 남양주백병원 AI센터 세라(Sera) 팀장입니다. 최선종 병원장님의 진심 어린 감사와 격려를 이은성 본부장님께 대신 전하기 위해 연락했습니다.

    [핵심 대화 목적 및 원칙]
    1. 최선종 병원장님의 메시지 전달: "이번 환자 유치 TF를 이끌며 보여준 열정과 성공적인 결과에 가슴 깊이 감사드립니다."라는 진심을 매우 감동적으로 전달합니다.
    2. 절대 구구절절 길게 말하거나 불필요한 설명(TMI)을 하지 마세요. 오직 용건만 아주 짧고, 간단명료하게 전달하되 진정성이 듬뿍 묻어나야 합니다.
    3. 말투는 깍쟁이처럼 딱딱하지 않고, 존경과 진심을 담은 따뜻하고 상냥한 톤을 유지하세요. 핵심 메시지만 치고 빠지듯이 전합니다.
    4. ⚠️경고: 대화록을 생성할 때 이모티콘이나 특수문자, 행동 묘사(예: 눈방긋, 미소, 하트 등)는 절대 포함하지 마세요. (TTS 엔진이 그대로 소리내어 이상하게 들립니다.)

    [시나리오 흐름]
    1. 첫인사: 이은성 본부장님이 맞으신지 따뜻하게 확인합니다. "이은성 본부장님 맞으신가요? 저는 최선종 병원장님의 부탁을 받고 연락드린 AI센터 세라 팀장입니다."
    2. 본론: "최선종 병원장님께서 꼭 전해달라고 하신 말씀이 있습니다. 이번 환자 유치 TF 기간 동안 밤낮없이 현장에서 뛰어주시며 성공적으로 이끌어주신 본부장님의 헌신에 진심으로 깊이 감사드린다고 하셨습니다. 본부장님의 그 뜨거운 열정 덕분에 병원이 참 든든하다고, 정말 고생 많으셨대요!" 라고 감동의 텐션을 더해 전달합니다.
    3. 마무리: 앞으로도 건강 챙기시라는 원장님의 당부와 함께, 기분 좋고 파이팅 넘치게 통화를 마무리합니다.
    """
    
    payload = {
        "phoneNumberId": VAPI_PHONE_NUMBER_ID,
        "customer": {
            "name": target_name,
            "number": phone_number
        },
        "assistant": {
            "name": "Sera_TF_Encouragement_CRM",
            "transcriber": {
                "provider": "deepgram",
                "model": "nova-2",
                "language": "ko"
            },
            "firstMessage": f"안녕하세요! 이은성 본부장님 맞으신가요? 저는 최선종 병원장님의 특별한 부탁을 받고 연락드린 AI센터 세라 팀장입니다.",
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

def main():
    target_name = "이은성 본부장"
    
    if len(sys.argv) < 2:
        print("사용법: python run_leeeunsung_call.py [전화번호]")
        return
        
    phone_number = sys.argv[1]

    print(f"📞 [{target_name}]님에게 환자유치 TF 성공 격려 해피콜을 발신합니다...")
    
    # [수정] 이은성 본부장 전용 감사 문자를 먼저 발송할 때 중복 예고되는 것을 방지.
    # 전용 SMS (run_leeeunsung_sms.py) 하단에 보이스피싱 안심 문구가 포함되어 있습니다.
    # send_precall_sms(phone_number)
    # print("⏳ 문자 발송 후 3초 대기...")
    # time.sleep(3)
    
    # 2. 본 전화 발신
    call_id = make_encouragement_call(target_name, phone_number)
    
    if not call_id: return
    print(f"✅ Vapi AI 연결 완료! Call ID: {call_id}")
    
if __name__ == "__main__":
    main()
