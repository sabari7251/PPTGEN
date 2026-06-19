from pydantic import BaseModel
from typing import Optional


# --- Request Models ---
# What the user sends to our API

class PresentationRequest(BaseModel):
    topic: str
    theme: Optional[str] = "professional"


# --- LLM Response Models ---
# What we expect the LLM to return (used to validate the JSON)

class SlideContent(BaseModel):
    title: str
    content: list[str]
    image_prompt: str | None = None
    image_path: str | None = None


class PresentationContent(BaseModel):
    title: str
    slides: list[SlideContent]
