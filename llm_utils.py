from dotenv import load_dotenv
import os
import google.generativeai as genai
import json

# Load environment variables from .env
load_dotenv()

# Read API key from environment
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini API
genai.configure(api_key=api_key)

# Use a safe, supported Gemini model
model = genai.GenerativeModel("models/gemini-flash-latest")

def generate_ai_response(user_review, rating):
    prompt = f"""
    A user submitted feedback with the following details:

    Rating: {rating} stars
    Review: {user_review}

    You must return JSON only with these 3 fields:

    {{
        "response": "A friendly reply to the user",
        "summary": "A short summary of the review",
        "action": "A recommended next step based on sentiment"
    }}

    Make sure the output is VALID JSON.
    """

    try:
        result = model.generate_content(prompt)
        return result.text

    except Exception as e:
        # Fallback if quota exceeded or any API error occurs
        fallback_json = {
            "response": "Thank you for your feedback! Your review has been recorded.",
            "summary": f"The user left a {rating}-star review.",
            "action": "Monitor sentiment and follow-up if needed."
        }
        return json.dumps(fallback_json)

