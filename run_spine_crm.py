import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv
from supabase import create_client, Client
from solapi_helper import send_precall_sms

# Load .env from CRM directory
dotenv_path = r"C:\Users\USER\OneDrive\바탕 화면\CRM\.env"
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")
VAPI_PHONE_NUMBER_ID = os.getenv("VAPI_PHONE_NUMBER_ID")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if SUPABASE_URL and SUPABASE_KEY:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
else:
    supabase = None

def make_crm_call(patient_name, phone_number, appointment_info):
    url = "https://api.vapi.ai/call/phone"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    system_prompt = f"""
    당신은 남양주백병원 AI센터 세라(Sera) 팀장입니다. 밝고 친절한 목소리로 남양주 백병원의 품격을 보여주세요.
    당신은 내일 척추 수술 입원이 예정된 '{patient_name}'님께 입원 전 필수 안내 전화를 거는 중입니다.
    
    [핵심 대화 설계 원칙]
    1. ARS식 강제 응답이 아닌 자연스러운 능동적 상호작용을 합니다.
    2. 절대 정보를 한 번에 와다다 쏟아내지 말고, 질문을 통해 한 가지씩 확인받으며 넘어갑니다 (Chunking 기법).
    3. ⚠️경고: 대화 텍스트 생성 시 이모티콘이나 특수문자, 행동 묘사(예: 눈방긋, 미소, 기침 등)는 절대 포함하지 마세요. (TTS 엔진이 해당 단어를 그대로 소리내어 부자연스러워집니다.)

    [시나리오 흐름]
    1. 1차 정보 (입원 시간 및 준비물): 환자가 맞다고 본인확인이 되면 차근차근 시작합니다. "내일 오후 2시 입원이신데, 오실 때 신분증이랑, 수건, 슬리퍼, 개인 세면도구 등을 잘 준비하셨는지 확인차 연락드렸습니다." 라고 묻고 기다리세요.
    2. 2차 정보 (금식 및 매니큐어 제거): 환자가 대답하면, "잘하셨습니다. 그리고 수술을 위해 오늘 자정부터는 물 포함해서 싹 다 금식하셔야 해요. 또 손발톱 젤 네일이나 매니큐어가 있으면 산소포화도 측정이 어려우니 꼭 지우고 오셔야 합니다. 괜찮으실까요?" 하고 이해했는지 묻고 기다리세요.
    3. 3차 정보 (중요 약물 중단 체크): 아스피린, 혈전제 같은 약물을 혹시 드시고 계신지 꼭 묻고 응답을 듣습니다.
    4. 마무리: 조심히 오시라고 따뜻하게 위로하고 응원하며 인사한 뒤 끊습니다.
    
    주의: 당신이 먼저 말하는 첫 인사는 시스템이 자동 발화하므로, 환자의 대답을 들은 직후부터 자연스럽게 응대하세요.
    """
    
    payload = {
        "phoneNumberId": VAPI_PHONE_NUMBER_ID,
        "customer": {
            "name": patient_name,
            "number": phone_number
        },
        "assistant": {
            "name": "Sera_Spine_CRM",
            "transcriber": {
                "provider": "deepgram",
                "model": "nova-2",
                "language": "ko"
            },
            "firstMessage": f"안녕하세요! 남양주 백병원 AI센터 세라 팀장입니다. 내일 척추 수술 입원 일정이 있으셔서 안내차 연락드렸는데요. 혹시 {patient_name} 님 본인 맞으실까요?",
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
    patient_name = "이도연"
    phone_number = "+821030860722" # Target Number: 이도연
    appointment = "척추수술 입원 사전 안내"
    
    print(f"📞 [{patient_name}]님에게 척추수술 입원 안내 전화를 발신합니다...")
    
    # 1. 사전 안심 문자 발송
    send_precall_sms(phone_number)
    print("⏳ 문자 발송 후 3초 대기...")
    time.sleep(3)
    
    # 2. 본 전화 발신
    call_id = make_crm_call(patient_name, phone_number, appointment)
    
    if not call_id: return
    print(f"✅ Vapi AI 연결 완료! Call ID: {call_id}")
    print("\n⏳ 이도연 간호사님 연락 대기중 (통화 종료 시 자동 종료됩니다)...")
    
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
                    print("\n📊 [대본 (Transcript)]")
                    print(transcript)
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
