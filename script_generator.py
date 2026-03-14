from groq import Groq

client = Groq(api_key="pawan make API key")

def generate_script(topic):

    prompt = f"Write a short YouTube video script about {topic}"

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="llama-3.1-8b-instant"
    )

    script = chat_completion.choices[0].message.content

    return script