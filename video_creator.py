from moviepy import ImageClip, concatenate_videoclips, AudioFileClip

def create_video(images, voice):

    clips = []

    for img in images:
        clip = ImageClip(img).with_duration(4)
        clips.append(clip)

    video = concatenate_videoclips(clips)

    audio = AudioFileClip(voice)

    video = video.with_audio(audio)

    video.write_videofile("output/video.mp4", fps=24)

    return "output/video.mp4"