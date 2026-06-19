import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

from models import PresentationContent
from themes import get_theme


# Folder where generated PPTX files are saved
GENERATED_DIR = os.path.join(os.path.dirname(__file__), "generated")

# Create the folder if it doesn't exist
os.makedirs(GENERATED_DIR, exist_ok=True)


def hex_to_rgb(hex_color: str):
    """Convert a hex color string like '1B2A4A' to RGBColor."""
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    return RGBColor(r, g, b)


def set_slide_background(slide, hex_color: str):
    """Set the background color of a slide."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = hex_to_rgb(hex_color)


def add_slide_image(slide, image_path: str | None, left, top, width, height):
    """Add an image inside the given area without stretching it."""
    if not image_path or not os.path.exists(image_path):
        return False

    try:
        # Add the picture at its original size first so we know its shape.
        picture = slide.shapes.add_picture(image_path, left, top)

        # Use the smaller scale so the whole image fits inside the area.
        scale = min(width / picture.width, height / picture.height)
        picture.width = int(picture.width * scale)
        picture.height = int(picture.height * scale)

        # Center the image inside the available area.
        picture.left = int(left + (width - picture.width) / 2)
        picture.top = int(top + (height - picture.height) / 2)
        return True
    except (OSError, ValueError):
        # A missing or invalid image should not stop PPT generation.
        return False


def create_pptx(presentation_data: PresentationContent, theme_name: str = "professional"):
    """
    Convert the LLM's JSON content into a PPTX file.

    This is the main function that builds the PowerPoint:
    1. Creates a blank presentation
    2. Adds a title slide (first slide from LLM)
    3. Adds content slides (remaining slides)
    4. Applies theme colors and fonts
    5. Saves the file to the 'generated/' folder
    6. Returns the file path

    Args:
        presentation_data: PresentationContent model (validated JSON from LLM)
        theme_name: Which theme to apply for styling

    Returns:
        str: Full path to the saved .pptx file
    """

    # Get theme colors/fonts (defaults to professional if theme not found)
    theme = get_theme(theme_name)
    if theme is None:
        theme = get_theme("professional")

    # Create a new blank presentation
    prs = Presentation()

    # Set slide width and height (standard 16:9 widescreen)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    slides_data = presentation_data.slides

    for i, slide_data in enumerate(slides_data):

        if i == 0:
            # --- TITLE SLIDE (first slide) ---
            slide = prs.slides.add_slide(prs.slide_layouts[6])  # Layout 6 = blank slide
            set_slide_background(slide, theme["bg_color"])

            # Use a two-column title slide when an image is available.
            has_image = add_slide_image(
                slide,
                slide_data.image_path,
                Inches(7.3), Inches(1.3), Inches(5.2), Inches(5.2)
            )

            # Add title text box (centered, large)
            left = Inches(1)
            top = Inches(2)
            width = Inches(5.8) if has_image else Inches(11.333)
            height = Inches(2)
            title_box = slide.shapes.add_textbox(left, top, width, height)
            title_frame = title_box.text_frame
            title_frame.word_wrap = True

            title_para = title_frame.paragraphs[0]
            title_para.text = presentation_data.title
            title_para.font.size = Pt(theme["title_font_size"] + 10)
            title_para.font.bold = True
            title_para.font.color.rgb = hex_to_rgb(theme["title_color"])
            title_para.font.name = theme["font_name"]
            title_para.alignment = PP_ALIGN.CENTER

            # Add subtitle (first slide's title as subtitle)
            sub_left = Inches(1) if has_image else Inches(2)
            sub_top = Inches(4.5)
            sub_width = Inches(5.8) if has_image else Inches(9.333)
            sub_height = Inches(1.5)
            subtitle_box = slide.shapes.add_textbox(sub_left, sub_top, sub_width, sub_height)
            subtitle_frame = subtitle_box.text_frame
            subtitle_frame.word_wrap = True

            subtitle_para = subtitle_frame.paragraphs[0]
            subtitle_para.text = slide_data.title
            subtitle_para.font.size = Pt(theme["content_font_size"] + 4)
            subtitle_para.font.color.rgb = hex_to_rgb(theme["accent_color"])
            subtitle_para.font.name = theme["font_name"]
            subtitle_para.alignment = PP_ALIGN.CENTER

            # Add bullet points below subtitle if they exist
            if slide_data.content:
                bullet_top = Inches(5.5)
                bullet_box = slide.shapes.add_textbox(sub_left, bullet_top, sub_width, Inches(1.5))
                bullet_frame = bullet_box.text_frame
                bullet_frame.word_wrap = True

                for j, point in enumerate(slide_data.content):
                    if j == 0:
                        para = bullet_frame.paragraphs[0]
                    else:
                        para = bullet_frame.add_paragraph()
                    para.text = point
                    para.font.size = Pt(theme["content_font_size"] - 2)
                    para.font.color.rgb = hex_to_rgb(theme["text_color"])
                    para.font.name = theme["font_name"]
                    para.alignment = PP_ALIGN.CENTER

        else:
            # --- CONTENT SLIDE (all other slides) ---
            slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
            set_slide_background(slide, theme["bg_color"])

            # Add an accent line at top of slide
            line_left = Inches(0.8)
            line_top = Inches(0.4)
            line_width = Inches(2)
            line_height = Inches(0.06)
            accent_line = slide.shapes.add_shape(
                1,  # Rectangle shape
                line_left, line_top, line_width, line_height
            )
            accent_line.fill.solid()
            accent_line.fill.fore_color.rgb = hex_to_rgb(theme["accent_color"])
            accent_line.line.fill.background()

            # Slide title
            title_left = Inches(0.8)
            title_top = Inches(0.6)
            title_width = Inches(11.5)
            title_height = Inches(1)
            title_box = slide.shapes.add_textbox(title_left, title_top, title_width, title_height)
            title_frame = title_box.text_frame
            title_frame.word_wrap = True

            title_para = title_frame.paragraphs[0]
            title_para.text = slide_data.title
            title_para.font.size = Pt(theme["title_font_size"])
            title_para.font.bold = True
            title_para.font.color.rgb = hex_to_rgb(theme["title_color"])
            title_para.font.name = theme["font_name"]

            # Place the generated image on the right side of the slide.
            has_image = add_slide_image(
                slide,
                slide_data.image_path,
                Inches(8.2), Inches(1.8), Inches(4.4), Inches(5.1)
            )

            # Bullet points
            content_left = Inches(1.2)
            content_top = Inches(2)
            content_width = Inches(6.4) if has_image else Inches(10.5)
            content_height = Inches(5)
            content_box = slide.shapes.add_textbox(content_left, content_top, content_width, content_height)
            content_frame = content_box.text_frame
            content_frame.word_wrap = True

            for j, point in enumerate(slide_data.content):
                if j == 0:
                    para = content_frame.paragraphs[0]
                else:
                    para = content_frame.add_paragraph()

                para.text = f"•  {point}"
                para.font.size = Pt(theme["content_font_size"])
                para.font.color.rgb = hex_to_rgb(theme["text_color"])
                para.font.name = theme["font_name"]
                para.space_after = Pt(12)  # Add spacing between bullet points

    # Generate a safe filename from the presentation title
    safe_title = presentation_data.title.replace(" ", "_").replace("/", "_")[:50]
    filename = f"{safe_title}.pptx"
    file_path = os.path.join(GENERATED_DIR, filename)

    # Save the file
    prs.save(file_path)

    return file_path
