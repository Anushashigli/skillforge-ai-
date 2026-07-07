from google import genai
from config import RESEARCHER

def research_goal(api_key, plan):
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"{RESEARCHER}\n\nPlan:\n{plan}"
    )

    return response.text

