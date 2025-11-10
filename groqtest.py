from groq import Groq
from config import apikey

client = Groq(api_key=apikey)

response = client.chat.completions.create(
    model="llama3-8b-8192",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that writes clear responses.",
        },
        {"role": "user", "content": "write an essay on christmas"},
    ],
    temperature=1,
    max_tokens=512,
    top_p=1,
    frequency_penalty=0,
    presence_penalty=0,
)

print(response.choices[0].message.content.strip())
