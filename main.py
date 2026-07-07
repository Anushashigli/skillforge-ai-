import os
from dotenv import load_dotenv

from agents.planner import plan_goal
from agents.researcher import research_goal
from agents.coach import coach_user
from agents.reviewer import review_output

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

goal = input("Enter your goal: ")

print("\n===== PLANNER =====")
plan = plan_goal(api_key, goal)
print(plan)

print("\n===== RESEARCHER =====")
research = research_goal(api_key, plan)
print(research)

print("\n===== COACH =====")
coaching = coach_user(api_key, research)
print(coaching)

print("\n===== REVIEWER =====")
review = review_output(api_key, coaching)
print(review)