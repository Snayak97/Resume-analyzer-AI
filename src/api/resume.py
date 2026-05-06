from fastapi import APIRouter, UploadFile, File
from services.parser import extract_text_from_pdf
from services.llm import analyze_resume_with_llm
from services.validator import clean_json

router = APIRouter()

# @router.post("/analyze-resume")
# async def analyze_resume(file: UploadFile = File(...)):

#     text = extract_text_from_pdf(file.file)

#     raw = analyze_resume_with_llm(text)

#     parsed = clean_json(raw)

#     if not parsed:
#         return {
#             "error": "LLM returned invalid JSON",
#             "raw": raw
#         }

#     return parsed

@router.post("/analyze-resume")
async def analyze_resume(file: UploadFile = File(...)):

    text = extract_text_from_pdf(file.file)

    raw = analyze_resume_with_llm(text)

    parsed = clean_json(raw)

    if not parsed:
        return {
            "status": "failed",
            "message": "LLM returned invalid output",
            "raw": raw
        }

    return {
        "status": "success",
        "data": parsed
    }