from google import genai
from config import PLANNER

def plan_goal(api_key, goal):
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"{PLANNER}\n\nUser Goal: {goal}"
    )

    return response.text