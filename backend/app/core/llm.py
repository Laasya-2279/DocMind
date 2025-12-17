import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Configure Gemini using Google AI Studio key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


def generate_text(prompt: str) -> str:
    """
    Generate text using Gemini via Google AI Studio SDK.
    """
    # Use the latest flash model - fast and efficient
    model = genai.GenerativeModel("models/gemini-2.5-flash")
    response = model.generate_content(prompt)
    return response.text