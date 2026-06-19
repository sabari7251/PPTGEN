# Theme definitions for presentations
# Each theme is a simple dictionary — no classes needed
# You can easily add new themes by copying an existing one and changing the values


THEMES = {
    "professional": {
        "name": "Professional",
        "bg_color": "1B2A4A",       # Dark navy background
        "title_color": "FFFFFF",     # White titles
        "text_color": "D4D4D4",      # Light gray text
        "accent_color": "4A90D9",    # Blue accent
        "font_name": "Calibri",
        "title_font_size": 32,
        "content_font_size": 18,
        # These are used in the LLM prompt to change the AI's writing style
        "tone": "formal and professional",
        "style_instructions": "Use clear, business-appropriate language. Focus on key takeaways and actionable insights.",
    },

    "corporate": {
        "name": "Corporate",
        "bg_color": "0D1117",       # Near-black background
        "title_color": "58A6FF",     # Bright blue titles
        "text_color": "C9D1D9",      # Silver text
        "accent_color": "1F6FEB",    # Deep blue accent
        "font_name": "Arial",
        "title_font_size": 34,
        "content_font_size": 18,
        "tone": "executive and data-driven",
        "style_instructions": "Use concise, results-oriented language. Include metrics and strategic points where possible.",
    },

    "education": {
        "name": "Education",
        "bg_color": "FFFFFF",       # White background
        "title_color": "2D3748",     # Dark gray titles
        "text_color": "4A5568",      # Medium gray text
        "accent_color": "3182CE",    # Friendly blue accent
        "font_name": "Georgia",
        "title_font_size": 30,
        "content_font_size": 18,
        "tone": "educational and easy to understand",
        "style_instructions": "Use simple language. Explain concepts clearly. Add examples where helpful. Make it student-friendly.",
    },

    "startup_pitch": {
        "name": "Startup Pitch",
        "bg_color": "0F0F1A",       # Deep dark background
        "title_color": "F97316",     # Bright orange titles
        "text_color": "E2E8F0",      # Light text
        "accent_color": "8B5CF6",    # Purple accent
        "font_name": "Calibri",
        "title_font_size": 36,
        "content_font_size": 18,
        "tone": "energetic, persuasive, and visionary",
        "style_instructions": "Use bold, compelling language. Focus on the problem, solution, market opportunity, and impact. Make investors excited.",
    },
}


def get_theme(theme_name: str):
    """Get a theme by name. Returns None if theme doesn't exist."""
    return THEMES.get(theme_name)


def get_all_theme_names():
    """Get list of all available theme names."""
    return list(THEMES.keys())
