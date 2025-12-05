import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

API_URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "HTTP-Referer": "http://localhost:8501",
    "X-Title": "DeepSeek R1 Life Planner",
}

def ask_deepseek(task, deadline=None, reasoning=False):

    if not OPENROUTER_API_KEY:
        return {"error": "OpenRouter API key missing in .env"}

    system_prompt = """
You are DeepSeek R1 — an advanced reasoning assistant.
You create structured life plans with deep reasoning.

Your response MUST have:
1. Goal Breakdown
2. Step-by-Step Plan
3. Timeline
4. Risks and Solutions
5. Motivation Summary

If reasoning ON → include chain-of-thought.
If OFF → do NOT include chain-of-thought.
"""

    user_prompt = f"Task: {task}\nDeadline: {deadline}\nReasoning Mode: {reasoning}"

    payload = {
        "model": "deepseek/deepseek-r1",   # ⭐ Correct OpenRouter model name
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    }

    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload)
        data = response.json()

        # Handle API errors
        if "error" in data:
            return {"error": data["error"]}

        # Extract text
        answer = data["choices"][0]["message"]["content"]
        return {"response": answer}

    except Exception as e:
        return {"error": str(e)}
