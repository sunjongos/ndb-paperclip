import os
import subprocess
import base64
from email.message import EmailMessage
import json

def create_and_send():
    msg = EmailMessage()
    msg['To'] = 'sunjongos@gmail.com'
    msg['Subject'] = '🏥 도수치료 관리급여 전략: 옵시디언 동적 지식 그래프 (Interactive HTML)'
    msg.set_content('요청하신 도수치료 관리급여 전환에 따른 옵시디언(Obsidian) 뷰 형태의 동적 지식 그래프(HTML) 파일을 첨부해 드립니다.\n다운로드 후 브라우저에서 여시면 마우스 줌인/줌아웃과 노드 상호작용이 가능합니다.\n\n해당 문서는 이미 메인 장기 메모리(Luca_Memory_Vault)에 안전하게 커밋 완료되었습니다.')

    file_path = r"C:\Users\sunjo\Desktop\AIagent_antigravity\ontology_interactive.html"
    with open(file_path, 'rb') as f:
        msg.add_attachment(f.read(), maintype='text', subtype='html', filename='도수치료_온톨로지_지식그래프.html')

    # Base64url encode the entire MIME message
    encoded_message = base64.urlsafe_b64encode(msg.as_bytes()).decode()
    
    # Payload for the Gmail API
    json_payload = json.dumps({"raw": encoded_message})
    
    # Write to a file to avoid command-line length limits on Windows Space
    payload_file = "mail_payload.json"
    with open(payload_file, "w") as f:
        f.write(json_payload)
        
    print("GWS CLI를 통해 이메일을 발송합니다...")
    # Use array to avoid shell escape hell
    cmd = [
        "gws.cmd", "gmail", "users.messages", "send",
        "--params", '{"userId": "me"}',
        "--json", json_payload
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True, shell=False)

    print("STDOUT:", result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)

    if result.returncode == 0:
        print("✅ 성공적으로 첨부파일이 전송되었습니다!")
    else:
        print("❌ 전송 실패")

if __name__ == "__main__":
    create_and_send()
