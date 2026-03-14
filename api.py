from fastapi import FastAPI
from script_generator import generate_script

app = FastAPI()

@app.get("/generate")

def generate(topic: str):

    script = generate_script(topic)

    return {"script": script}