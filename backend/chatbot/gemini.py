import os
from google import genai

client=genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_response(user_message):
    response=client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=user_message
    )
    return response.text