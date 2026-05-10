from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from src.report_parser import parse_report
from src.llm_handler import get_explanation
from src.flagging import flag_values
import tempfile
import os
import shutil

app = FastAPI(title="SehatAI API")

# Allow React frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "SehatAI API is running ✅"}

@app.post("/upload-report")
async def upload_report(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    suffix = os.path.splitext(file.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    try:
        # Step 1: Parse the report
        print(" Parsing report...")
        report_text = parse_report(tmp_path)

        # Step 2: Get AI explanation
        print(" Getting AI explanation...")
        explanation = get_explanation(report_text)

        # Step 3: Flag abnormal values
        print(" Flagging abnormal values...")
        flags = flag_values({})

        return {
            "status": "success",
            "report_text": report_text,
            "explanation": explanation,
            "flags": flags
        }

    finally:
        os.unlink(tmp_path)