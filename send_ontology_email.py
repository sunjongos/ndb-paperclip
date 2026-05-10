import os
import sys
import base64
from email.message import EmailMessage

# google_workspace skill auth.py import
sys.path.insert(0, r"C:\Users\sunjo\Desktop\luca 연구자동화에이전트\.agent\skills\google_workspace")
from auth import authenticate_google_workspace
from googleapiclient.discovery import build

def send_email():
    print("인증 정보를 로드하고 Gmail 서비스를 초기화합니다...")
    creds = authenticate_google_workspace()
    service = build('gmail', 'v1', credentials=creds)

    msg = EmailMessage()
    msg['To'] = 'sunjongos@gmail.com'
    msg['Subject'] = '🏥 도수치료 관리급여 전략: 옵시디언 동적 지식 그래프 (Attachment)'
    msg.set_content('원장님,\n\n요청하신 "도수치료 관리급여 전환 전략" 관련 동적 지식 그래프(HTML) 파일을 첨부하여 보내드립니다.\n다운로드 후 크롬이나 엣지 등 웹 브라우저에서 열어보시면 마석을 이리저리 당기고 확인할 수 있는 옵시디언(Obsidian) 스타일의 온톨로지가 작동합니다.\n\n장기 메모리 및 지식 그래프 이식 작업(Git Push) 또한 정상 완료되었습니다.\n\n편안한 밤 보내십시오!\n- Antigravity AI Agent 올림')

    file_path = r"C:\Users\sunjo\Desktop\AIagent_antigravity\ontology_interactive.html"
    with open(file_path, 'rb') as f:
        msg.add_attachment(f.read(), maintype='text', subtype='html', filename='도수치료_온톨로지_그래프.html')

    encoded_message = base64.urlsafe_b64encode(msg.as_bytes()).decode()
    create_message = {'raw': encoded_message}

    try:
        sent_message = service.users().messages().send(userId="me", body=create_message).execute()
        print(f"✅ 성공적으로 이메일을 발송했습니다! Message ID: {sent_message['id']}")
    except Exception as e:
        print(f"❌ 이메일 전송 실패: {e}")

if __name__ == '__main__':
    send_email()
