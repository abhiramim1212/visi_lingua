import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def translate_text(text, target_lang="en"):
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = f"Translate the following text to the language code '{target_lang}'. Return ONLY the translated text.\n\nText: {text}"
    response = model.generate_content(prompt)
    return response.text.strip()
