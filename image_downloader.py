import requests
import os

def download_images(topic):

    urls = [
        "https://picsum.photos/1280/720",
        "https://picsum.photos/1280/720",
        "https://picsum.photos/1280/720"
    ]

    paths = []

    for i,url in enumerate(urls):

        img = requests.get(url)

        path = f"output/img{i}.jpg"

        with open(path,"wb") as f:
            f.write(img.content)

        paths.append(path)

    return paths