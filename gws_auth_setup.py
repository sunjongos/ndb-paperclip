import os
import json
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

# 사용할 API 스코프 정의 (메일 발송, 캘린더, 드라이브 등 필수 권한)
SCOPES = [
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/calendar.events',
    'https://www.googleapis.com/auth/drive.file'
]

def authenticate_gws():
    creds = None
    # 1. 기존에 저장된 토큰이 있는지 확인
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # 2. 토큰이 없거나, 만료되었을 경우
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("[System] 토큰이 만료되었습니다. Refresh Token을 사용하여 백그라운드에서 자동 갱신합니다...")
            creds.refresh(Request())
        else:
            print("[System] 최초 인증이 필요합니다. 브라우저 팝업을 띄웁니다...")
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            # access_type="offline" 필수 (그래야 Refresh Token을 발급받아 자동 갱신이 가능함)
            creds = flow.run_local_server(port=0, access_type='offline', prompt='consent')

        # 3. 발급/갱신된 토큰을 파일로 영구 저장
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
        print("[System] 인증 완료! token.json 파일이 성공적으로 저장/갱신 되었습니다.")
    else:
        print("[System] 이미 유효한 토큰이 존재합니다. 인증을 건너뜁니다.")

if __name__ == '__main__':
    print("=== Google Workspace (G-Cloud) Auth & Auto-Refresh Setup ===")
    try:
        authenticate_gws()
    except Exception as e:
        print(f"인증 중 오류 발생: {e}")
