from google import genai
from config import COACH

def coach_user(api_key, research):
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"{COACH}\n\nResearch:\n{research}"
    )

    return response.text