import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def generate_code(user_requirement):

    prompt = f"""
You are an expert software developer.

Generate clean and efficient code based on the following requirement:

Requirement:
{user_requirement}

Only return code. No explanation.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]