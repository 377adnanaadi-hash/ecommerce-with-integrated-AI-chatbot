import os
from google import genai

client=genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_response(user_message, products):

    prompt = f"""
    You are an e-commerce shopping assistant.

    Here are the available products:
    {products}

    User question:
    {user_message}

    Answer the user based only on the available product information.
    If a product is not available, say so.
    """

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    return response.text