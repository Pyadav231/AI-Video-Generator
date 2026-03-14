from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

def upload_video(video_file, title):

    youtube = build("youtube", "v3")

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": "AI generated video"
            },
            "status": {"privacyStatus": "private"}
        },
        media_body=MediaFileUpload(video_file)
    )

    request.execute()