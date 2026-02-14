"""
CodeShot Configuration Settings
================================
Purpose: Centralized configuration for model, UI, and prompts
Dependencies: None (pure Python)
"""

import os

# ============================================
# MODEL SETTINGS
# ============================================

# Using Moondream 2B - best accuracy for code extraction
# Note: Model is ~3.74GB and will download on first run
# This is a one-time download - subsequent runs load from cache instantly
MODEL_ID = "vikhyatk/moondream2"
MODEL_REVISION = "2024-08-26"  # Stable revision
DEVICE = "cpu"  # CPU-only for Windows laptop compatibility
DTYPE = "float32"  # Use float16 only if GPU available

# Model download cache directory
CACHE_DIR = os.path.join(os.path.expanduser("~"), ".cache", "huggingface")

# ============================================
# UI SETTINGS
# ============================================

PAGE_TITLE = "CodeShot - AI Code Explainer"
PAGE_ICON = "💻"
LAYOUT = "wide"

# Image constraints
MAX_IMAGE_SIZE = (1920, 1080)  # Resize larger images for faster processing
MAX_FILE_SIZE_MB = 10

# Supported image formats
SUPPORTED_FORMATS = ["image/png", "image/jpeg", "image/jpg"]

# ============================================
# SUPPORTED PROGRAMMING LANGUAGES
# ============================================

SUPPORTED_LANGUAGES = [
    "Python",
    "JavaScript", 
    "TypeScript",
    "Java",
    "C++",
    "C#",
    "Go",
    "Rust",
    "Ruby",
    "PHP",
    "HTML",
    "CSS",
    "SQL",
    "Bash",
    "PowerShell",
]

# ============================================
# EXPLANATION LEVELS
# ============================================

EXPLANATION_LEVELS = {
    "beginner": "Explain like I'm new to programming. Use simple terms and avoid jargon.",
    "intermediate": "Explain with moderate technical detail. Assume basic programming knowledge.",
    "advanced": "Provide expert-level analysis. Include design patterns, performance considerations, and best practices.",
}

# ============================================
# MOONDREAM PROMPTS
# ============================================

# OCR Extraction Prompt
EXTRACT_PROMPT = """Extract all code from this image. 
Preserve exact formatting, indentation, and line breaks. 
Output only the code, no explanations or commentary."""

# Language Detection Prompt
LANGUAGE_DETECT_PROMPT = """What programming language is this code written in? 
Answer with just the language name (e.g., Python, JavaScript, Java)."""

# Code Explanation Template
EXPLAIN_PROMPT_TEMPLATE = """This is {language} code. {level}

Explain:
1. What this code does overall
2. Line-by-line breakdown of key sections
3. Important concepts or patterns used
4. Potential issues or improvements

Code:
{code}"""

# Bug Detection Prompt
BUG_DETECT_PROMPT = """Analyze this code for potential bugs, errors, or bad practices:

{code}

List any issues found with specific line numbers and severity (critical/warning/suggestion)."""

# ============================================
# PERFORMANCE SETTINGS
# ============================================

# Target metrics from context.md
TARGET_EXTRACTION_ACCURACY = 0.80  # 80%+
TARGET_LANGUAGE_DETECTION_ACCURACY = 0.90  # 90%+
TARGET_PROCESSING_TIME_SECONDS = 30  # <30 seconds per image
TARGET_RAM_USAGE_GB = 8  # <8GB during inference

# Progress indicators
SHOW_PROGRESS_BARS = True
SHOW_INFERENCE_TIME = True

# ============================================
# ERROR MESSAGES
# ============================================

ERROR_MODEL_LOAD_FAILED = """
❌ Failed to load Moondream model.

**Possible causes:**
- Insufficient RAM (8GB minimum required)
- Incomplete model download
- Network connection issues

**Solutions:**
1. Close other applications to free RAM
2. Restart the application
3. Check internet connection for model download
"""

ERROR_IMAGE_TOO_LARGE = "Image file is too large. Maximum size: {max_size}MB"
ERROR_INVALID_FORMAT = "Invalid image format. Supported formats: PNG, JPEG, JPG"
ERROR_EXTRACTION_FAILED = "Code extraction failed. Try a higher resolution screenshot with better contrast."
ERROR_NO_CODE_DETECTED = "No code detected in the image. Please upload a screenshot containing code."

# ============================================
# CACHE SETTINGS
# ============================================

# Streamlit caching
USE_MODEL_CACHE = True  # Cache model in session state
CLEAR_CACHE_ON_ERROR = True

# ============================================
# DEVELOPMENT FLAGS
# ============================================

DEBUG_MODE = False  # Set to True for verbose logging
SHOW_RAM_USAGE = True  # Display RAM consumption
ENABLE_PROFILING = False  # Performance profiling
