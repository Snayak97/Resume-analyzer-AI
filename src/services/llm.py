import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

# def analyze_resume_with_llm(text: str):
#     prompt = f"""
# You are a professional ATS resume analyzer.

# Return ONLY valid JSON.

# Schema:
# {{
#   "name": string,
#   "skills": [string],
#   "experience_years": number,
#   "job_roles": [string],
#   "summary": string,
#   "confidence_score": number
# }}

# Rules:
# - No explanation
# - No markdown
# - No extra text
# - If unknown, use null

# Resume:
# {text}
# """





#     response = requests.post(OLLAMA_URL, json={
#         "model": "llama3.2:3b",
#         "prompt": prompt,
#         "stream": False
#     })

#     return response.json()["response"]



def analyze_resume_with_llm(text: str):
    prompt = f"""
You are a PRODUCTION Resume Analyzer.

Return ONLY valid JSON.

OUTPUT SCHEMA:
{{
  "name": string,
  "skills": [string],
  "experience_years": number,
  "job_roles": [string],
  "summary": string,
  "confidence_score": number
}}

RULES:
- No explanation
- No markdown
- No extra text

Resume:
{text}
"""

    response = requests.post(OLLAMA_URL, json={
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    })

    return response.json()["response"]