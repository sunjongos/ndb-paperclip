import os
import pickle
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# If modifying these scopes, delete the file token.pickle.
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

def get_authenticated_service():
    """Authenticates the user using OAuth2 and stores credentials in token.pickle."""
    creds = None
    # The file token.pickle stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    token_path = os.path.join(os.path.dirname(__file__), 'token.pickle')
    client_secrets_path = os.path.join(os.path.dirname(__file__), 'client_secrets.json')
    
    if os.path.exists(token_path):
        with open(token_path, 'rb') as token:
            creds = pickle.load(token)
            
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(client_secrets_path):
                raise FileNotFoundError(
                    f"[{client_secrets_path}] 파일을 찾을 수 없습니다. "
                    "구글 클라우드 콘솔에서 다운로드한 OAuth 제이슨 파일을 이 경로에 넣고 "
                    "'client_secrets.json'으로 이름을 변경해주세요."
                )
            flow = InstalledAppFlow.from_client_secrets_file(
                client_secrets_path, SCOPES)
            # Run the local server for auth
            creds = flow.run_local_server(port=8080)
            
        # Save the credentials for the next run
        with open(token_path, 'wb') as token:
            pickle.dump(creds, token)

    return build('youtube', 'v3', credentials=creds)

def upload_video(youtube, file_path, title, description, tags, category_id="22", privacy_status="private"):
    """
    Uploads a video to YouTube.
    category_id "22" is for People & Blogs. 
    privacy_status can be "public", "private", or "unlisted".
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Video file not found: {file_path}")

    print(f"Uploading video: {file_path}...")
    
    body = {
        'snippet': {
            'title': title,
            'description': description,
            'tags': tags,
            'categoryId': category_id
        },
        'status': {
            'privacyStatus': privacy_status,
            'selfDeclaredMadeForKids': False
        }
    }

    # Call the API's videos.insert method to create and upload the video.
    insert_request = youtube.videos().insert(
        part=','.join(body.keys()),
        body=body,
        media_body=MediaFileUpload(file_path, chunksize=-1, resumable=True)
    )

    response = None
    while response is None:
        status, response = insert_request.next_chunk()
        if status:
            print(f"Uploaded {int(status.progress() * 100)}%")

    print(f"\nUpload Complete! Video ID: {response.get('id')}")
    return response

if __name__ == '__main__':
    # Test authentication when run directly
    print("Testing YouTube API Authentication...")
    try:
        get_authenticated_service()
        print("Authentication successful! 'token.pickle' saved.")
    except Exception as e:
        print(f"Authentication failed: {str(e)}")
