import os
import sys
import time
from datetime import datetime

# Import local modules
from youtube_uploader import get_authenticated_service, upload_video
from fal_video_generator import generate_shorts

# Import Unified Agent SDK
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
try:
    from shared.agent_core_sdk import AgentMemory
except ImportError:
    pass # Fallback if SDK is unavailable

LATEST_VIDEO_PATH = os.path.join(os.path.dirname(__file__), "latest_fai_shorts.mp4")

# 임시 루나 기획안 (실제 환경에서는 메모리나 파일에서 읽어옴)
DEFAULT_LUNA_SCRIPT = """우리는 남양주 백병원입니다.
첨단 스마트병원으로의 도약을 준비합니다.
접수부터 진료까지 AI가 모든 것을 지원합니다.
최첨단 로봇 수술과 정밀 의료로 완치율을 극대화합니다.
환자 한 분 한 분의 데이터를 AI가 실시간으로 분석합니다.
가장 빠르고 정확한 회복 플랜을 제시합니다.
의료진과 AI가 협력하여 생명을 구하는 진짜 스마트 병원.
우리는 완전히 다른 차원의 치유 경험을 약속합니다."""

DEFAULT_LUNA_PROMPTS = [
    "Vertical 9:16, A futuristic hospital exterior with sleek glass design, bright morning light",
    "Vertical 9:16, A highly detailed modern hospital reception, AI holograms assisting patients",
    "Vertical 9:16, An AI screen displaying glowing digital medical data, high tech, cinematic, hospital",
    "Vertical 9:16, Advanced robotic surgical arm in a glowing operating room",
    "Vertical 9:16, A doctor looking at a glowing holographic patient chart",
    "Vertical 9:16, A patient comfortably resting in a high-tech healing pod, soft glowing lights",
    "Vertical 9:16, A human doctor and an AI humanoid shaking hands in a bright hospital hallway",
    "Vertical 9:16, The futuristic smart hospital at sunset, glowing golden lights"
]

def make_video_job():
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 영식이가 FAI.AI 영상 제작 준비를 시작해유!")
    
    # 1. Generate Video
    try:
        print("🤖 [영식이]: 루나 실장님이 짜준 기획안을 바탕으로 프리미엄 영상을 뽑아볼게유.")
        output = generate_shorts(DEFAULT_LUNA_SCRIPT, DEFAULT_LUNA_PROMPTS, LATEST_VIDEO_PATH)
        
        if output:
            print(f"🤖 [영식이]: 영상 생성 완료! 파일은 {output} 에 있슈.")
        else:
            print("🤖 [영식이]: 대장님이 생성을 취소하셨거나 에러가 났구먼유.")
            
    except Exception as e:
        print(f"🤖 [영식이]: 앗, API 렌더링 중에 문제가 생겼구먼유! 에러: {str(e)}")
        if 'AgentMemory' in globals():
            AgentMemory.ingest_error("영식이", "fal_video_generator.generate_shorts", e)
        return

def upload_youtube_job():
    if not os.path.exists(LATEST_VIDEO_PATH):
        print(f"🤖 [영식이]: 아직 만들어진 영상이 없어유! '영상 하나 만들어봐' 명령을 먼저 내려주시라요.")
        return

    # 3. Upload to YouTube
    try:
        print("🤖 [영식이]: 대기 중이던 영상을 유튜브 채널에 업로드 시작할게유. 잠시만 기다리시라요...")
        youtube_service = get_authenticated_service()
        
        title = f"닥터아이 스마트 비전 쇼츠 🚀 - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
        description = (
            "이 영상은 FAI.AI 슈퍼컴퓨터 파이프라인과 다중 에이전트(루나-영식이) 협업으로 자동 생성된 영상입니다.\n\n"
            "#DrEye #Oculomics #Piehealthcare #스마트병원 #AI에이전트"
        )
        tags = ["AI로봇", "스마트병원", "자동화", "의료AI", "ConnectAILAB"]
        
        upload_video(
            youtube=youtube_service,
            file_path=LATEST_VIDEO_PATH,
            title=title,
            description=description,
            tags=tags,
            privacy_status="public" 
        )
        print("🤖 [영식이]: 유튜브 채널 업로드 무사히 완료했슈! 다음 작업 대기할게유.\n")
        
        if 'AgentMemory' in globals():
            AgentMemory.ingest("영식이", f"유튜브 쇼츠 업로드 성공: {title}", tags=["유튜브업로드", "Success"])
            
    except Exception as e:
        print(f"🤖 [영식이]: 업로드 중 문제가 생겼슈: {str(e)}")
        if 'AgentMemory' in globals():
            AgentMemory.ingest_error("영식이", "youtube_uploader.upload_video", e)

def interactive_shell():
    print("================================================")
    print(" 🚀 유튜브 자동화 에이전트 [영식이] 활성화 🚀 ")
    print(" (옵션: 영식아 / 영상 하나 만들어봐 / 유튜브 채널에 올려줘 / 종료)")
    print("================================================\n")
    
    while True:
        try:
            user_input = input(">> 대장님 명령을 내려주세유 : ").strip()
            
            if user_input in ["영식아", "영식이"]:
                print("🤖 [영식이]: 넵! 대장님 부르셨어유? 유튜브 렌더링/업로드 빵빵하게 대기 중이슈!")
                
            elif "영상" in user_input and "만들" in user_input:
                make_video_job()
                
            elif "올려" in user_input and ("채널" in user_input or "유튜브" in user_input):
                upload_youtube_job()
            
            elif user_input in ["종료", "끝", "exit", "quit"]:
                print("🤖 [영식이]: 대장님 명 받잡고 퇴근하겠습니다요~ 슝!")
                sys.exit(0)
            
            else:
                if user_input:
                    print("🤖 [영식이]: 쪼까 어렵게 말씀하셔서 못 알아들었슈. '영상 하나 만들어봐' 아니면 '유튜브에 올려줘' 라고 말씀해주시라요~")
        
        except KeyboardInterrupt:
            print("\n🤖 [영식이]: 강제 종료 신호가 들어왔구먼유. 퇴근할게유~")
            sys.exit(0)
        except Exception as e:
            print(f"🤖 [영식이 에러 발생]: {e}")
            if 'AgentMemory' in globals():
                AgentMemory.ingest_error("영식이", "interactive_shell_loop", e)

if __name__ == "__main__":
    interactive_shell()
