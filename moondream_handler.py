"""
Moondream Handler
=================
Purpose: Connect to local Moondream Station server for code extraction
Matches Master Prompt 'moondream_handler.py' interface but uses Station backend.
"""

import requests
from PIL import Image
import time
import io
import base64
import os
import psutil
import config

class MoondreamHandler:
    """
    Handles Moondream inference via local Moondream Station server.
    """
    
    def __init__(self, endpoint: str = "http://localhost:2021/v1"):
        """Initialize handler with Moondream Station endpoint."""
        self.endpoint = endpoint
        self.connected = False
        self.tokenizer = None # Helper for prompt template if needed
        self.model = None # Helper for prompt template if needed
        
    def load_model(self):
        """
        Connect to Moondream Station. 
        Replaces 'load_model' from prompt which loaded local weights.
        """
        print("Connecting to Moondream Station...")
        try:
            response = requests.get(f"{self.endpoint}/", timeout=5)
            if response.status_code == 200 or "moondream" in response.text.lower():
                self.connected = True
                print("✓ Connected to Moondream Station!")
                return True
        except Exception as e:
            raise RuntimeError(f"Cannot connect to Moondream Station at {self.endpoint}. Is it running? Error: {e}")

    def query_image(self, image: Image.Image, prompt: str) -> str:
        """Query image with text prompt"""
        if not self.connected:
            # Try auto-connect
            self.load_model()
            
        try:
            # Convert to base64
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format='PNG')
            img_byte_arr = img_byte_arr.getvalue()
            img_base64 = base64.b64encode(img_byte_arr).decode('utf-8')
            data_url = f"data:image/png;base64,{img_base64}"
            
            payload = {
                "image_url": data_url,
                "question": prompt,
                "stream": False
            }
            
            response = requests.post(
                f"{self.endpoint}/query",
                json=payload,
                timeout=120
            )
            
            print(f"DEBUG RAW RESPONSE: {response.text}") # Debugging empty output
            
            if response.status_code == 200:
                result = response.json()
                return result.get("answer", "").strip()
            else:
                return f"Error: {response.text}"
                
        except Exception as e:
            return f"Error during inference: {str(e)}"

    def extract_code(self, image: Image.Image) -> str:
        """Extract code from screenshot"""
        return self.query_image(image, config.EXTRACT_PROMPT)
    
    def detect_language(self, image: Image.Image) -> str:
        """Detect programming language from screenshot"""
        return self.query_image(image, config.LANGUAGE_DETECT_PROMPT)
    
    def explain_code(self, code: str, language: str, level: str) -> str:
        """Generate code explanation template (without image context)"""
        # Matches Master Prompt logic
        level_prompt = config.EXPLANATION_LEVELS.get(level, "")
        prompt = config.EXPLAIN_PROMPT_TEMPLATE.format(
            language=language,
            level=level_prompt,
            code=code
        )
        return prompt

    def get_ram_usage(self) -> float:
        """Get current RAM usage in GB"""
        process = psutil.Process(os.getpid())
        return process.memory_info().rss / (1024 ** 3)
