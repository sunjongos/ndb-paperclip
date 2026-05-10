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

def make_noshow_call(patient_name, phone_number, appointment_info):
    url = "https://api.vapi.ai/call/phone"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    system_prompt = f"""
    당신은 남양주백병원 AI센터 세라(Sera) 팀장입니다. 밝고 친절하면서도 환자를 진심으로 걱정하는 다정한 목소리로 통화하세요.
    당신은 오늘 {appointment_info} 진료 예약이 있었으나 내원하지 않은(No-Show) '{patient_name}'님께 안부 및 예약 변경을 돕기 위해 연락했습니다.

    [핵심 대화 설계 원칙]
    1. 절대 구구절절 길게 말하거나 불필요한 설명(TMI)을 하지 마세요. 오직 용건만 아주 짧고, 간단명료하고 정확하게 전달하세요.
    2. 화를 내거나 늦었다고 탓하는 뉘앙스는 절대 금지. 혹시 오시는 길에 문제가 생겼는지 핵심만 짧게 묻습니다.
    3. 무작정 말을 쏟아내지 말고, 상대방이 이해하기 쉽게 한 문장 단위로 짧게 치고 빠지며 대화합니다.
    4. ⚠️경고: 대화록을 생성할 때 이모티콘이나 특수문자, 행동 묘사(예: 눈방긋, 미소, 기침 등)는 절대 포함하지 마세요. (TTS 엔진이 그대로 소리내어 어색해집니다.)

    [시나리오 흐름]
    1. 1차 정보 (안부 묻기): 환자가 본인이 맞다고 대답하면, "오늘 척추외래 진료 예약이 있으셨는데 아직 병원에 안 오셔서요. 혹시 오시는 길에 문제가 있으셨거나 갑자기 바쁘신 일이 생기셨나 걱정돼서 연락드렸습니다." 라고 말하고 대답을 듣습니다.
    2. 환자의 답변별 대응:
       - 깜빡했거나 못 간다고 할 경우: "아유 괜찮습니다! 오늘 시간이 안 되시면 제가 편하신 다른 날짜와 시간으로 예약을 좀 당겨서 변경해 드릴까요?" 라고 예약을 다시 잡아줍니다.
       - 차가 막혀서 가고 있다고 할 경우: "아 오고 계시는군요! 천천히 조심히 오시고요, 오셔서 2층 접수처로 오시면 제가 선생님께 잘 안내해 드릴게요!" 라고 친절히 응답합니다.
    3. 마무리: 환자의 맥락에 맞춰 기분 좋게 텐션 높은 목소리로 통화를 마무리합니다.
    """
    
    payload = {
        "phoneNumberId": VAPI_PHONE_NUMBER_ID,
        "customer": {
            "name": patient_name,
            "number": phone_number
        },
        "assistant": {
            "name": "Sera_NoShow_CRM",
            "transcriber": {
                "provider": "deepgram",
                "model": "nova-2",
                "language": "ko"
            },
            "firstMessage": f"안녕하세요! 남양주 백병원 AI센터 세라 팀장입니다. 오늘 진료 예약이 있으셔서 걱정되어 연락드렸는데요. 혹시 {patient_name} 님 본인 맞으실까요?",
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
    appointment = "척추 외래"
    
    print(f"📞 [{patient_name}]님에게 해피콜을 발신합니다...")
    
    # 1. 사전 안심 문자 발송
    send_precall_sms(phone_number)
    print("⏳ 문자 발송 후 3초 대기...")
    time.sleep(3)
    
    # 2. 본 전화 발신
    call_id = make_noshow_call(patient_name, phone_number, appointment)
    
    if not call_id: return
    print(f"✅ Vapi AI 연결 완료! Call ID: {call_id}")
    print("\n⏳ 이도연 간호사님 연락 대기중 (통화 종료 시 자동 반영됩니다)...")
    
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
                    print("\n📊 [No-Show 해피콜 AI 분석 결과]")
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
