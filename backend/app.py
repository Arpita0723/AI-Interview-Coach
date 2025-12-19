from fastapi import FastAPI, UploadFile, File
from resume_analyzer import analyze_resume
from save_output import save_json
import shutil
import os

app = FastAPI(title="AI Interview Coach")

@app.get("/")
def home():
    return {"status": "Backend running"}

@app.post("/analyze-resume/")
def analyze_resume_api(file: UploadFile = File(...)):
    os.makedirs("data/resumes", exist_ok=True)

    file_path = f"data/resumes/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = analyze_resume(file_path)
    save_json(result, "latest_resume")

    return result
