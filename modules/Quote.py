import requests

def get_quote():
    try:
        response = requests.get("https://api.quotable.io/random", timeout=5)  # ✅ reliable API
        if response.status_code == 200:
            data = response.json()
            return data.get("content", "Stay positive and keep smiling!")  # fallback if no content
        else:
            return "Error: Could not fetch quote."
    except Exception as e:
        return "Keep going, you're doing great!"  # fallback quote
