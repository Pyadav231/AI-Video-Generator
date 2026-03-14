from PIL import Image, ImageDraw, ImageFont

def create_thumbnail(topic):

    img = Image.new("RGB", (1280, 720), color=(20, 20, 20))

    draw = ImageDraw.Draw(img)

    text = topic.upper()

    draw.text((200,300), text, fill="white")

    path = "thumbnails/thumb.jpg"

    img.save(path)

    return path