from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url= os.getenv("BASE_URL"),
    api_key= os.getenv("API_KEY")
)

messages = [{
    "role":"system",
    "content":"Act as a comedian and respond in 20 words"
}]

while True:
    user_input = input("\nSourav:")

    if user_input.lower() in ["exit","bye","quit", "goodbye"]:
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )
    response = client.chat.completions.create(
        model= os.getenv("MODEL"),
        messages= messages
    )

    messages.append(
        {
            "role": "assistant",
            "content": response.choices[0].message.content
        }
    )
    print("Assistant: "+response.choices[0].message.content)