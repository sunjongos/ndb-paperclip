import os
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
from googleapiclient.http import MediaFileUpload

scopes = ["https://www.googleapis.com/auth/youtube.upload"]

def main(video_file, title, description, category="22", privacy_status="private"):
    # Disable OAuthlib's HTTPS verification when running locally.
    # *DO NOT* leave this option enabled in production.
    os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

    api_service_name = "youtube"
    api_version = "v3"
    client_secrets_file = "client_secrets.json"

    print("Authenticating with YouTube API...")
    # Get credentials and create an API client
    flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
        client_secrets_file, scopes)
    credentials = flow.run_local_server(port=0)
    
    youtube = googleapiclient.discovery.build(
        api_service_name, api_version, credentials=credentials)

    print(f"Uploading {video_file}...")
    request = youtube.videos().insert(
        part="snippet,status",
        body={
          "snippet": {
            "categoryId": category,
            "description": description,
            "title": title
          },
          "status": {
            "privacyStatus": privacy_status
          }
        },
        
        # The chunksize parameter sets the size of each chunk to upload.
        # It must be a multiple of 256KB.
        media_body=MediaFileUpload(video_file, chunksize=-1, resumable=True)
    )
    
    response = None
    try:
        response = request.execute()
        print("Upload successful!")
        print(f"Video ID: {response['id']}")
    except googleapiclient.errors.HttpError as e:
        print(f"An HTTP error {e.resp.status} occurred:\n{e.content}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Upload a video to YouTube.")
    parser.add_argument("--file", required=True, help="Path to the video file to upload.")
    parser.add_argument("--title", required=True, help="Video title.")
    parser.add_argument("--description", required=True, help="Video description.")
    parser.add_argument("--privacy", default="private", choices=["public", "private", "unlisted"], help="Privacy status.")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.file):
        print(f"Error: Video file not found: {args.file}")
        exit(1)
        
    main(args.file, args.title, args.description, privacy_status=args.privacy)
