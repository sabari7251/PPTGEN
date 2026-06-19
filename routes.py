import os

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from models import PresentationRequest
from llm import generate_presentation_content
from ppt_generator import create_pptx
from themes import get_all_theme_names, get_theme
from services.image_generator import generate_slide_image

router = APIRouter()


@router.post("/generate")
def generate_presentation(request: PresentationRequest):
    """
    Main endpoint — takes a topic (and optional theme), generates a PPTX file.

    Flow:
    1. Validate the theme name
    2. Call LLM to generate structured content
    3. Convert content to PPTX
    4. Return the file as a download

    This is similar to your LeaveIQ routes — receive request, process, return response.
    The only difference is we return a FILE instead of JSON.
    """

    # Step 1: Validate theme
    theme_name = request.theme or "professional"

    if get_theme(theme_name) is None:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid theme '{theme_name}'. Available themes: {get_all_theme_names()}"
        )

    # Step 2: Call LLM to generate content
    try:
        presentation_data = generate_presentation_content(request.topic, theme_name)
        
        for slide in presentation_data.slides:
            image_path = generate_slide_image(
                slide.image_prompt
            )
            slide.image_path = image_path
            
    except ValueError as e:
        # LLM returned invalid JSON
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # LLM API call failed
        raise HTTPException(status_code=500, detail=f"Failed to generate content: {str(e)}")

    # Step 3: Create PPTX file
    try:
        file_path = create_pptx(presentation_data, theme_name)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create presentation: {str(e)}")

    # Step 4: Verify file exists and return it
    if not os.path.exists(file_path):
        raise HTTPException(status_code=500, detail="Generated file not found")

    # Get just the filename for the download
    filename = os.path.basename(file_path)

    # FileResponse sends the file as a download to the user
    # media_type tells the browser this is a PowerPoint file
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation"
    )


@router.get("/themes")
def list_themes():
    """Return all available themes. Simple and useful for the frontend later."""
    return {"themes": get_all_theme_names()}
