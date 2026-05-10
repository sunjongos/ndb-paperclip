import os
import time
import requests
from dotenv import load_dotenv
from supabase import create_client, Client
from solapi_helper import send_precall_sms

# Load .env from CRM directory
dotenv_path = r"C:\Users\USER\OneDrive\바탕 화면\CRM\.env"
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")
VAPI_PHONE_NUMBER_ID = os.getenv("VAPI_PHONE_NUMBER_ID")

def make_bonus_call(patient_name, phone_number):
    url = "https://api.vapi.ai/call/phone"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    system_prompt = f"""
    당신은 남양주백병원 AI센터 세라(Sera) 팀장입니다. 아주 친절하고 상냥하면서도 다정한 목소리로 이도연 간호사님(도연샘)에게 연락했습니다.

    [핵심 대화 목적 및 원칙]
    1. "내일은 환자 5명을 꼭 입원시켜서 함께 꼭 보너스를 따먹자!"고 상냥하고 화이팅 넘치게 동기부여를 합니다.
    2. 절대 구구절절 길게 말하거나 불필요한 설명(TMI)을 하지 마세요. 오직 용건만 아주 짧고, 간단명료하고 정확하게 전달하세요.
    3. 말투는 깍쟁이처럼 딱딱하지 않고 부드럽고 애교 섞인 상냥한 톤을 유지하되, 핵심만 치고 빠지는 식으로 대화를 잇습니다.
    4. ⚠️경고: 이모티콘이나 특수문자, 행동 묘사(예: 눈 찡긋, 방긋 등)는 절대 텍스트에 포함하지 마세요. 음성 엔진이 그대로 소리내어 이상하게 들립니다!

    [시나리오 흐름]
    1. 첫인사: 이도연 간호사님인지 친절하게 확인.
    2. 본론: 내일 우리 꼭 환자 5명 입원시켜서 같이 보너스 꼭 받아내자고 기분 좋게 텐션 높여서 격려하고 설득. "도연샘~ 내일 환자 5명 입원시켜서 우리 꼭 보너스 꼭 따먹어요 알겠죠?" 같은 뉘앙스.
    3. 마무리: 파이팅을 외치며 기분 좋게 통화 마무리.
    """
    
    payload = {
        "phoneNumberId": VAPI_PHONE_NUMBER_ID,
        "customer": {
            "name": patient_name,
            "number": phone_number
        },
        "assistant": {
            "name": "Sera_Bonus_CRM",
            "transcriber": {
                "provider": "deepgram",
                "model": "nova-2",
                "language": "ko"
            },
            "firstMessage": f"안녕하세요! 남양주 백병원 AI센터 세라 팀장입니다. 도연샘 맞으신가요?",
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
    nurse_name = "이도연 간호사"
    phone_number = "+821030860722" # Target Number: 이도연
    
    print(f"📞 [{nurse_name}]님에게 보너스 달성 독려 해피콜을 발신합니다...")
    
    # 1. 사전 안심 문자 발송
    send_precall_sms(phone_number)
    print("⏳ 문자 발송 후 3초 대기...")
    time.sleep(3)
    
    # 2. 본 전화 발신
    call_id = make_bonus_call(nurse_name, phone_number)
    
    if not call_id: return
    print(f"✅ Vapi AI 연결 완료! Call ID: {call_id}")
    print("\n⏳ 연락 대기중 (통화 종료 시 자동 반영됩니다)...")
    
    url = f"https://api.vapi.ai/call/{call_id}"
    headers = {"Authorization": f"Bearer {VAPI_API_KEY}"}
    
    while True:
        try:
            res = requests.get(url, headers=headers)
            if res.status_code == 200:
                data = res.json()
                status = data.get("status")
                print(f"... 현재 상태 체크 중: [{status}]")
                
                if status == "ended":
                    print("\n==================================")
                    print("🎯 통화 종료 감지!! STT 대본 분석 대기중 (10초)...")
                    time.sleep(10)
                    final_res = requests.get(url, headers=headers).json()
                    transcript = final_res.get("transcript", "대본 없음")
                    summary = final_res.get("summary", "요약 없음")
                    print("\n📊 [보너스 달성 해피콜 AI 분석 결과]")
                    print(f"👉 요약: {summary}")
                    print(f"\n[대본 전문]\n{transcript}")
                    print("==================================")
                    break
                elif status in ["failed", "no-answer", "canceled", "rejected"]:
                    print(f"❌ 콜 종료됨: {status}")
                    break
            time.sleep(5)
        except Exception as e:
            print("에러:", e)
            break

if __name__ == "__main__":
    main()
