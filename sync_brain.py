import sys
import os
import shutil
import subprocess
from pathlib import Path
import datetime

# ==========================================
# Luca Brain Sync Script
# - push: 퇴근시 기억 보존 (로컬 -> GitHub)
# - pull: 출근시 최신 기억 다운로드 (GitHub -> 로컬)
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
BRAIN_REPO_DIR = BASE_DIR / "luca_brain"
LOCAL_DB_PATH = BASE_DIR / "memory_layer" / "luca_memory.db"
REMOTE_DB_PATH = BRAIN_REPO_DIR / "luca_memory.db"

def run_cmd(cmd, cwd=None):
    print(f"▶ 실행 중: {' '.join(cmd)}")
    subprocess.run(cmd, cwd=cwd, check=True)

def ensure_repo():
    """luca_brain 레포지토리가 없으면 clone 합니다."""
    if not BRAIN_REPO_DIR.exists():
        print("❗️ luca_brain 레포지토리가 로컬에 없습니다. 클론을 진행합니다...")
        run_cmd(["git", "clone", "https://github.com/sunjongos/luca_brain.git"], cwd=BASE_DIR)

def push_brain():
    print("\n[🧠] 루카 두뇌 업로드 (퇴근시 기억보존) 시작...\n")
    ensure_repo()

    if not LOCAL_DB_PATH.exists():
        print(f"❌ 오류: 로컬 DB 파일이 없습니다. 경로를 확인하세요: {LOCAL_DB_PATH}")
        sys.exit(1)
        
    print("📁 로컬 DB -> luca_brain 레포지토리로 복사 중...")
    shutil.copy2(LOCAL_DB_PATH, REMOTE_DB_PATH)
    
    print("⬆️  GitHub로 푸시 중...")
    try:
        run_cmd(["git", "add", "luca_memory.db"], cwd=BRAIN_REPO_DIR)
        
        # Check if there are changes to commit
        res = subprocess.run(["git", "status", "--porcelain"], cwd=BRAIN_REPO_DIR, capture_output=True, text=True)
        if not res.stdout.strip():
            print("✅ 변경된 기억 데이터가 없습니다. (푸시 생략)")
        else:
            now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            run_cmd(["git", "commit", "-m", f"Auto-backup brain data: {now_str}"], cwd=BRAIN_REPO_DIR)
            run_cmd(["git", "push", "origin", "main"], cwd=BRAIN_REPO_DIR)
            print("🎉 퇴근 전 기억 보존(업로드)이 완료되었습니다!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Git 명령 중 오류가 발생했습니다: {e}")
        sys.exit(1)

def pull_brain():
    print("\n[🧠] 최신 두뇌 다운로드 (출근시 기억다운로드) 시작...\n")
    
    if not BRAIN_REPO_DIR.exists():
        ensure_repo()
    else:
        print("⬇️  GitHub에서 최신 기억 동기화 (git pull) 중...")
        try:
            # 먼저 fetch 후 rebase를 통해 로컬 변경사항을 안전하게 병합
            run_cmd(["git", "pull", "--rebase", "origin", "main"], cwd=BRAIN_REPO_DIR)
        except subprocess.CalledProcessError as e:
            print(f"\n❌ Git Pull 중 오류 발생: {e}")
            sys.exit(1)
            
    # 원격 경로 확인 (예전에 memory_layer 폴더 안에 들어갔었을 수도 있음)
    active_remote_db = REMOTE_DB_PATH
    alt_remote_db = BRAIN_REPO_DIR / "memory_layer" / "luca_memory.db"
    
    if not active_remote_db.exists():
        if alt_remote_db.exists():
            active_remote_db = alt_remote_db
        else:
            print(f"❌ 오류: luca_brain 레포지토리에 DB 파일(luca_memory.db)이 존재하지 않습니다.")
            sys.exit(1)

    print(f"📁 luca_brain 레포지토리 -> 로컬 DB({LOCAL_DB_PATH})로 복사 중...")
    LOCAL_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(active_remote_db, LOCAL_DB_PATH)
    
    print("🎉 출근 후 최신 뇌 다운로드 및 복사가 완료되었습니다!")
    print("💡 이제 메모리 서버(memory_server.py)를 재시작 하거나 그대로 사용할 수 있습니다.")

def main():
    if len(sys.argv) < 2:
        print("==========================================")
        print("사용법:")
        print("  python sync_brain.py push   (루카 두뇌 업로드 - 퇴근 시)")
        print("  python sync_brain.py pull   (최신 두뇌 다운로드 - 출근 시)")
        print("==========================================")
        sys.exit(1)
        
    cmd = sys.argv[1].lower()
    
    if cmd == "push":
        push_brain()
    elif cmd == "pull":
        pull_brain()
    else:
        print(f"알 수 없는 명령어: {cmd}")
        print("사용 가능한 명령어: push, pull")
        sys.exit(1)

if __name__ == "__main__":
    main()
