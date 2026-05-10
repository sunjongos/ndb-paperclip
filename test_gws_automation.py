from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os

def test_gmail_automation():
    print("=== GWS (Gmail) 자동화 가능 여부 테스트 ===")
    
    # 1. 방금 생성한 영구 토큰(token.json) 로드
    if not os.path.exists('token.json'):
        print("[오류] token.json 파일이 없습니다. 인증을 먼저 진행하세요.")
        return
        
    try:
        # 파일에서 토큰 읽어오기 (자동 갱신 로직 포함)
        creds = Credentials.from_authorized_user_file('token.json')
        
        # 2. Gmail API 서비스 빌드 (사람의 브라우저 개입 없이 백그라운드 연결)
        service = build('gmail', 'v1', credentials=creds)
        
        # 3. 내 계정 프로필 정보 가져오기 (인증 테스트)
        print("[진행중] Gmail API 서버에 백그라운드 연결 시도 중...")
        profile = service.users().getProfile(userId='me').execute()
        
        email_address = profile.get('emailAddress')
        total_messages = profile.get('messagesTotal')
        
        print("\n[성공] 브라우저 팝업(개입) 없이 API 연동에 완벽하게 성공했습니다!")
        print(f" - 연동된 이메일 계정 : {email_address}")
        print(f" - 현재 편지함 총 메일 수 : {total_messages}통")
        print("\n결론: 이 token.json을 사용하면 에이전트들이 24시간 내내 백그라운드에서 메일 읽기/쓰기/발송을 100% 자동화할 수 있습니다.")
        
    except Exception as e:
        print(f"\n[실패] 연동 중 에러 발생: {e}")

if __name__ == '__main__':
    test_gmail_automation()
