import schedule
import time

from script_generator import generate_script
from voice_generator import generate_voice
from image_downloader import download_images
from video_creator import create_video
from thumbnail_generator import create_thumbnail

def create_video_pipeline():

    topic = "Artificial Intelligence"

    script = generate_script(topic)

    voice = generate_voice(script)

    images = download_images(topic)

    video = create_video(images, voice)

    thumb = create_thumbnail(topic)

    print("Video created:", video)
    print("Thumbnail:", thumb)

schedule.every().day.at("10:00").do(create_video_pipeline)

print("Auto posting started...")

while True:
    schedule.run_pending()
    time.sleep(60)