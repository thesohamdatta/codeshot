"""Utility functions"""

import config
from PIL import Image

def resize_image(image: Image.Image) -> Image.Image:
    """Resize image if too large"""
    if image.size[0] > config.MAX_IMAGE_SIZE[0] or image.size[1] > config.MAX_IMAGE_SIZE[1]:
        image.thumbnail(config.MAX_IMAGE_SIZE, Image.Resampling.LANCZOS)
    return image

def validate_image(uploaded_file) -> tuple[bool, str]:
    """
    Validate uploaded image
    
    Returns:
        (is_valid, error_message)
    """
    # Check file size
    file_size_mb = uploaded_file.size / (1024 * 1024)
    if file_size_mb > config.MAX_FILE_SIZE_MB:
        return False, f"File too large ({file_size_mb:.1f}MB). Max: {config.MAX_FILE_SIZE_MB}MB"
    
    # Check file type
    if uploaded_file.type not in ['image/png', 'image/jpeg', 'image/jpg']:
        return False, "Only PNG and JPEG images supported"
    
    return True, ""

def format_code_for_display(code: str, language: str) -> str:
    """Format code with syntax highlighting markers"""
    return f"```{language.lower()}\n{code}\n```"
