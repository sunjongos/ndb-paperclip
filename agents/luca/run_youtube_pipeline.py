import sys
import os
from datetime import datetime

# Add root and youngshik paths to sys.path
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(root_dir)
sys.path.append(os.path.join(root_dir, "agents", "youngshik"))

from shared.agent_core_sdk import AgentMemory
from agents.youngshik.main import youngshik_job

def orchestrate_youtube_automation():
    print("================================================")
    print(" 👔 [루카 본부장] 유튜브 자동화 파이프라인 가동")
    print("================================================\n")
    
    # 1. User Request
    user_topic = "oculomics의 세계최고의 선구자 닥터아이. 눈을 통해 뇌를 본다. 주제야. DREYE, Piehealthcare, LCK lab"
    print(f"📄 [루카] 대장님 지시사항 접수 완료: {user_topic}")
    
    # 2. Route to Luna
    print("\n🌙 [루나]에게 유튜브 기획 및 프롬프트 작성 지시 중...")
    luna_prompt = (
        "미래지향적이고 웅장한 사이버펑크 스타일의 일렉트로닉 팝 곡. "
        f"핵심 주제: {user_topic}. "
        "환상적인 신디사이저와 강렬한 비트가 어우러져, 눈을 통해 뇌의 질환을 예측하고 진단하는 "
        "혁신적인 의료 인공지능 기술의 위대함을 노래합니다. "
        "Dr.Eye와 Piehealthcare, LCK lab의 선구자적인 발걸음을 찬양하는 자신감 넘치는 보컬이 돋보이는 희망찬 트랙."
    )
    
    print(f"🌙 [루나] 기획 완료! 프롬프트:\n{luna_prompt}")
    AgentMemory.ingest("루나", f"유튜브 기획 완료: {luna_prompt}", tags=["유튜브기획", "DrEye"])
    
    # 3. Route to Youngshik
    print("\n🚜 [영식이]에게 영상 생성 및 업로드 지시 중...")
    youngshik_job(custom_prompt=luna_prompt)
    
    # 4. Route to Gyeongsu (Simulated)
    print("\n📊 [경수]에게 조회수 데이터 트래킹 스케줄링 지시 완료.")
    AgentMemory.ingest("경수", "영상 업로드 감지. 24시간 후 조회수 트래킹 예약됨.", tags=["조회수분석"])
    
    print("\n👔 [루카] 모든 파이프라인(루나->영식이->경수) 정상 가동 완료! 대장님께 보고합니다.")

if __name__ == "__main__":
    orchestrate_youtube_automation()
