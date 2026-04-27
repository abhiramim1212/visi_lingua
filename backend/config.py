import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

# Tesseract OCR Path (Modify based on OS)
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
