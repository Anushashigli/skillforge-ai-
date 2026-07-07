from google import genai
from config import REVIEWER

def review_output(api_key, coaching):
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"{REVIEWER}\n\nAnswer:\n{coaching}"
    )

    return response.text