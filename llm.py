import json
import os

from dotenv import load_dotenv
from openrouter import OpenRouter

from models import PresentationContent
from prompts import get_prompt, get_themed_prompt
from themes import get_theme

load_dotenv()

# Load config from .env instead of hardcoding (improvement over LeaveIQ pattern)
API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-120b:free")


def generate_presentation_content(topic: str, theme_name: str = "professional"):
    """
    Call the LLM to generate presentation content as structured JSON.

    This is similar to get_weekly_summary() in your LeaveIQ ai.py:
    - Build a prompt
    - Call OpenRouter
    - Parse the JSON response
    - Return a validated Pydantic model

    Returns: PresentationContent (Pydantic model)
    Raises: ValueError if LLM returns invalid JSON
    Raises: Exception if LLM API call fails
    """

    # Get the theme dictionary
    theme = get_theme(theme_name)

    # Pick the right prompt (basic or themed)
    if theme:
        prompt = get_themed_prompt(topic, theme)
    else:
        prompt = get_prompt(topic)

    # Call OpenRouter — same pattern as your LeaveIQ ai.py
    with OpenRouter(api_key=API_KEY) as client:
        response = client.chat.send(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"}
        )

    # Get the text response
    content = response.choices[0].message.content

    # Parse JSON string into a Python dictionary
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        raise ValueError("AI returned invalid JSON. Please try again.")

    # Validate the dictionary against our Pydantic model
    # This makes sure the JSON has "title" and "slides" with correct structure
    try:
        presentation = PresentationContent(**data)
    except Exception:
        raise ValueError("AI returned JSON in an unexpected format. Please try again.")

    return presentation


