from gtts import gTTS

def generate_voice(text):

    tts = gTTS(text)

    tts.save("output/voice.mp3")

    return "output/voice.mp3"