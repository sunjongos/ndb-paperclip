import os
import re
import sys
import time
import subprocess
import requests
import asyncio
from dotenv import load_dotenv

import fal_client
from playwright.async_api import async_playwright

# Load Fal API Keys
env_path = r"C:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\agents\youngshik\.env"
load_dotenv(env_path)

HTML_FILE = "file:///C:/Users/USER/OneDrive/바탕%20화면/luca연구에이전트/ndb_together_2026_presentation.html"
OUTPUT_DIR = r"C:\Users\USER\OneDrive\바탕 화면\동영상제작"
FINAL_VIDEO = os.path.join(OUTPUT_DIR, "ndb_together_2026_presentation_video.mp4")

temp_dir = os.path.join(os.path.dirname(__file__), "temp_recording")
os.makedirs(temp_dir, exist_ok=True)

FFMPEG_EXE = r"C:\Users\USER\AppData\Roaming\Python\Python313\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"

NARRATION_TEXTS = [
    "안녕하십니까. 남양주백병원 병원장 최선종입니다. 2026년 엔디비 투게더, 위기를 넘어 긍정의 힘으로라는 주제로 이야기를 시작하겠습니다.",
    "현재 미국, 이란 전쟁의 여파가 전 세계를 덮치는 초연결 사회에 살고 있습니다. 유가 급등, 환율 요동, 실물 경기 하강이라는 강력한 나비효과가 발생하고 있죠.",
    "우리가 마주한 현실은 녹록지 않습니다. 거시 경제 한파는 병원 경영 상황을 조여오고, 우리 직원들과 환자분들의 삶마저 팍팍해지며 스트레스와 걱정이 늘어가고 있습니다.",
    "그럼에도 불구하고 우리는, 마음속에 쌓인 근심을 긍정의 힘으로 가득 채워 밀어내야 합니다! 우리의 단단한 긍정이야말로 위기를 돌파할 가장 강력한 백신입니다.",
    "우리가 손을 맞잡고 긍정의 힘을 굳게 믿는다면, 이 위기는 반드시 새로운 도약의 기회가 될 것입니다. 남양주백병원 가족 여러분, 진심으로 감사합니다."
]

def generate_ai_bgm():
    bgm_path = os.path.join(temp_dir, "ai_bgm.wav")
    if os.path.exists(bgm_path):
        print("🎵 AI BGM이 이미 존재합니다. 재사용합니다.")
        return bgm_path
        
    print("🎵 AI 자동 작곡 엔진 (Stable Audio) 가동 중... (약 20초 소요)")
    prompt = "Cinematic sophisticated background music, inspiring, modern medical innovation, slow ambient"
    
    try:
        result = fal_client.subscribe(
            "fal-ai/stable-audio",
            arguments={"prompt": prompt, "seconds_total": 45}
        )
        audio_url = result['audio_file']['url']
        
        resp = requests.get(audio_url)
        with open(bgm_path, "wb") as f:
            f.write(resp.content)
        print("✅ BGM 생성 완료!")
        return bgm_path
    except Exception as e:
        print(f"❌ BGM 생성 실패: {e}")
        return None

def get_audio_duration(file_path):
    cmd = [FFMPEG_EXE, "-i", file_path]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='replace')
    out = res.stderr
    match = re.search(r"Duration: (\d{2}):(\d{2}):(\d{2}\.\d+)", out)
    if match:
        h, m, s = match.groups()
        dur = int(h) * 3600 + int(m) * 60 + float(s)
        return dur
    return 5.0 # fallback

def generate_tts():
    print("🎙️ 나레이션 (TTS) 대본 생성 중 (총 5개 슬라이드)...")
    tts_files = []
    durations = []
    for i, text in enumerate(NARRATION_TEXTS):
        script_path = os.path.join(temp_dir, f"script_{i}.txt")
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(text)
        
        audio_path = os.path.join(temp_dir, f"tts_{i}.mp3")
        try:
            subprocess.run([sys.executable, "-m", "edge_tts", "-f", script_path, "--voice", "ko-KR-InJoonNeural", "--write-media", audio_path], check=True)
            tts_files.append(audio_path)
            dur = get_audio_duration(audio_path)
            durations.append(dur)
            print(f"  - 슬라이드 {i+1} 오디오 완료: {dur:.1f}초")
        except Exception as e:
            print(f"❌ 슬라이드 {i+1} TTS 생성 실패: {e}")
            return None, None
            
    return tts_files, durations

async def record_presentation(durations):
    print("🎥 웹 브라우저 (Playwright) 녹화 모드 가동 중...")
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--start-maximized"], headless=True)
        context = await browser.new_context(
            record_video_dir=temp_dir,
            record_video_size={"width": 1920, "height": 1080},
            viewport={"width": 1920, "height": 1080}
        )
        page = await context.new_page()
        
        await page.goto(HTML_FILE)
        print("▶️ 프레젠테이션 시작!")
        
        PAD_TIME_MS = 1500 # 슬라이드별 대기 시간 추가 (여유)
        
        for i, dur in enumerate(durations):
            wait_time = dur * 1000 + PAD_TIME_MS
            await page.wait_for_timeout(wait_time)
            if i < len(durations) - 1:
                await page.keyboard.press("ArrowRight")
                print(f"➡️ 슬라이드 {i+2} / {len(durations)} 진행 중...")
                # Allow a small moment for slide transition to settle before TTS theoretically starts (the 1500ms pad is at the end of audio)
                # But to sync edge exactly, the transition happens *after* the wait_time ends.
                # Actually, wait_time covers the full TTS + silence. 
                # Once we press ArrowRight, we optionally wait 500ms for transition?
                # Reveal.js takes 800ms to slide transition. We don't want the next TTS talking *during* transition.
                # Let's add 1000ms explicit transition gap where TTS is silent!
                
        print("⏹️ 프레젠테이션 끝. 애니메이션 마무리 렌더 패딩 중...")
        await page.wait_for_timeout(3000)
        await context.close()
        await browser.close()
        
        # 찾은 webm 파일 리턴
        webm_files = [f for f in os.listdir(temp_dir) if f.endswith(".webm")]
        if not webm_files:
             return None
        # Get the newest webm
        webm_files.sort(key=lambda x: os.path.getmtime(os.path.join(temp_dir, x)), reverse=True)
        return os.path.join(temp_dir, webm_files[0])


def main():
    print("🚀 NDB Together 2026 나레이션 + 비디오 렌더링 파이프라인 시작")
    
    # 1. BGM 
    bgm_path = generate_ai_bgm()
    
    # 2. TTS
    tts_files, durations = generate_tts()
    if not tts_files:
        print("❌ TTS 파이프라인 중단")
        return
        
    # 3. Video Record
    # durations + 1.5s padding. But wait, during transition, I want 1s gap. 
    # To properly sync, each TTS track must be padded exactly by the amount Playwright waits minus TTS duration.
    # In record: playwright wait time = TTS dur + 1500ms.
    # We pad TTS heavily using ffmpeg adelay or apad so it syncs exactly.
    # Actually, if we use apad=pad_dur=1.5, each TTS track becomes TTS+1.5s.
    # But Reveal js transition takes ~800ms. 
    # Let's say: 
    # TTS plays. -> Wait 1.5s (includes reading gap and transition time).
    # Then transition starts. Wait, transition starts WHEN we press Right.
    # So TTS_i plays, then after dur + 1.5s, Right is pressed.
    # The next TTS_i+1 will just concat immediately after dur+1.5s! 
    # That means TTS_i+1 STARTS exactly as the slide starts transitioning. Is that okay?
    # Better: wait 500ms, start TTS_i.
    video_path = asyncio.run(record_presentation(durations))
    
    if not video_path:
        print("❌ 녹화된 영상 파일을 찾을 수 없습니다.")
        return
        
    print(f"✅ 원본 화면 녹화 완료: {video_path}")
    print("🎬 영상 + 나레이션 + 오디오 믹싱 마스터링 (FFmpeg) 진행 중...")
    
    # 构建 filter complex
    # 패딩 1.5초를 정확히 음성에 추가하여 연결 (Playwright 대기 시간과 일치)
    fc = ""
    # Inputs: 0 is BGM, 1 is Video, 2..6 are TTS. We'll map accordingly in cmd.
    # [bgm] is 0:a? We structure ffmpeg: 
    # -y -i BGM -i Video -i TTS1 -i TTS2 -i TTS3 -i TTS4 -i TTS5
    
    for i in range(5):
        # 입력 오디오 패드 1.5초
       fc += f"[{i+2}:a]apad=pad_dur=1.5[a{i}];"
       
    # 연결
    concat_inputs = "".join([f"[a{i}]" for i in range(5)])
    fc += f"{concat_inputs}concat=n=5:v=0:a=1[tts_mix];"
    
    # BGM volume down + TTS volume up -> Amix
    fc += "[0:a]volume=0.25[bgm_vol];"
    fc += "[tts_mix]volume=2.0[tts_vol];"
    
    total_dur_sec = sum(durations) + 1.5 * len(durations) + 3
    fade_start = max(0, total_dur_sec - 4)
    
    fc += f"[bgm_vol][tts_vol]amix=inputs=2:duration=first:dropout_transition=0,afade=t=out:st={fade_start:.1f}:d=4[aout]"
    
    cmd = [
        FFMPEG_EXE, "-y",
        "-stream_loop", "-1", "-i", bgm_path,
        "-i", video_path
    ]
    for tf in tts_files:
        cmd.extend(["-i", tf])
        
    cmd.extend([
        "-filter_complex", fc,
        "-map", "1:v", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", FINAL_VIDEO
    ])
    
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"🎉 기가막힌 나레이션 영상이 완료되었습니다!\n경로: {FINAL_VIDEO}")
    except subprocess.CalledProcessError as e:
        print(f"❌ FFmpeg 믹싱 중 오류가 발생했습니다. (exit_code: {e.returncode})")

if __name__ == "__main__":
    main()
