import google.generativeai as genai
import os
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def extract_text(image_path):
    """
    Extracts text from an image using Gemini 1.5 Flash Vision.
    Optimized for complex images like signboards and stylized fonts.
    """
    if not os.path.exists(image_path):
        return "Error: Image file not found."

    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        with open(image_path, "rb") as img:
            img_data = img.read()

        # Simple mime-type detection
        mime_type = "image/jpeg"
        if image_path.lower().endswith(".png"): mime_type = "image/png"
        elif image_path.lower().endswith(".webp"): mime_type = "image/webp"

        prompt = """
        ACT AS: An expert OCR and Signboard Analyst.
        TASK: Extract all text from this image.
        GUIDELINES:
        - If it's a signboard, maintain the visual hierarchy if possible.
        - Support multiple languages (Hindi, English, Regional Indian languages).
        - Ignore visual noise or logos.
        - Return ONLY the extracted text.
        """

        response = model.generate_content([
            {"mime_type": mime_type, "data": img_data},
            prompt
        ])
        
        return response.text.strip()
    except Exception as e:
        print(f"Vision OCR error: {e}")
        return "Error: Could not process image with Vision AI."
