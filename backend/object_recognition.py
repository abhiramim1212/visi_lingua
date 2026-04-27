import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def recognize_objects(image_path):
    # Use gemini-1.5-flash which is faster and supports multimodal better
    model = genai.GenerativeModel("gemini-1.5-flash")
    
    with open(image_path, "rb") as img:
        img_data = img.read()
        
    prompt = "Analyze this image with high precision. List all detectable objects, their approximate count, and a brief professional description of the overall scene."
    
    response = model.generate_content([
        {"mime_type": "image/jpeg", "data": img_data},
        prompt
    ])
    
    return response.text.strip()
