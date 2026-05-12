import os
from dotenv import load_dotenv
import anthropic
from app.prompts import build_prompt

load_dotenv()

client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)


def generate_reply(message,guest_name):
    prompt = build_prompt(message,guest_name)

    try:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.content[0].text

    except Exception as e:
        print("Claude Error:", e)
        return "Hi! Thank you for your message. Our team will get back to you shortly."