from script_generator import generate_script
from voice_generator import generate_voice
from image_downloader import download_images
from video_creator import create_video
from thumbnail_generator import create_thumbnail

topic = input("Enter video topic: ")

script = generate_script(topic)

voice = generate_voice(script)

images = download_images(topic)

video = create_video(images, voice)

thumbnail = create_thumbnail(topic)

print("Video:", video)
print("Thumbnail:", thumbnail)