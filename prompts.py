# LLM Prompt Templates
# Separated from llm.py so prompts are easy to find and edit
# (Same idea as keeping SQL queries readable in your LeaveIQ routes)


def get_prompt(topic: str) -> str:
    """Basic prompt for Phase 1 — no theme awareness."""

    return f"""
You are a presentation content generator.

Create a professional presentation on the topic: {topic}

Generate exactly 6 slides.

Return your response in this exact JSON format:

{{
  "title": "Presentation Title",
  "slides": [
    {{
      "title": "Slide Title",
      "content": [
        "Bullet point 1",
        "Bullet point 2",
        "Bullet point 3",
        "Bullet point 4"
      ],
      "image_prompt": "Professional illustration showing ..."
    }}
  ]
}}

Rules:
1. First slide should be a title/introduction slide with a brief overview.
2. Last slide should be a summary or conclusion slide.
3. Each slide should have 3 to 5 bullet points.
4. Content should be informative and well-structured.
5. Return ONLY valid JSON.
6. Do not wrap the response in markdown.
7. Do not use ```json.
8. Do not provide any explanation outside the JSON.

For each slide generate a detailed image_prompt.

The image_prompt should:
- Describe a visual scene
- Be suitable for AI image generation
- Be professional
- Be presentation friendly
- Contain no text overlays
"""


def get_themed_prompt(topic: str, theme: dict) -> str:
    """Theme-aware prompt for Phase 2 — uses theme tone and style."""

    theme_name = theme["name"]
    tone = theme["tone"]
    style_instructions = theme["style_instructions"]

    return f"""
You are a presentation content generator.

Create a {theme_name} presentation on the topic: {topic}

Theme: {theme_name}
Tone: {tone}
Style: {style_instructions}

Generate exactly 6 slides.

Return your response in this exact JSON format:

{{
  "title": "Presentation Title",
  "slides": [
    {{
      "title": "Slide Title",
      "content": [
        "Bullet point 1",
        "Bullet point 2",
        "Bullet point 3",
        "Bullet point 4"
      ]
    }},
    "image_prompt": "Professional illustration showing ..."
  ],
 
}}

Rules:
1. First slide should be a title/introduction slide with a brief overview.
2. Last slide should be a summary or conclusion slide.
3. Each slide should have 3 to 5 bullet points.
4. Content should be informative and well-structured.
5. Match the tone and style described above throughout all slides.
6. Return ONLY valid JSON.
7. Do not wrap the response in markdown.
8. Do not use ```json.
9. Do not provide any explanation outside the JSON.

For each slide generate a detailed image_prompt.

The image_prompt should:
- Describe a visual scene
- Be suitable for AI image generation
- Be professional
- Be presentation friendly
- Contain no text overlays
"""
