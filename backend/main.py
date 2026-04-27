from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import shutil

# Local imports
from ocr import extract_text
from translate import translate_text
from object_recognition import recognize_objects

app = FastAPI(title="Visilingua API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class TranslateRequest(BaseModel):
    text: str
    target_lang: str = "en"

@app.get("/")
async def root():
    return {"status": "online", "system": "Visilingua Language Core"}

@app.post("/ocr")
async def perform_ocr(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        text = extract_text(file_path)
        return {"text": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/translate")
async def perform_translation(request: TranslateRequest):
    try:
        translated = translate_text(request.text, request.target_lang)
        return {"translated_text": translated}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/object-recognition")
async def perform_object_recognition(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        description = recognize_objects(file_path)
        return {"description": description}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Use port 8002 to avoid conflict with CyberGuardian (8001)
    uvicorn.run(app, host="0.0.0.0", port=8002)
