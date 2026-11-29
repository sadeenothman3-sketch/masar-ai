import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai import errors
from pydantic import BaseModel

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODELS = ["gemini-3.5-flash", "gemini-3.8-flash", "gemini-3.7-flash"]


# ===== شكل التقرير اللي بدنا إياه =====
class Skill(BaseModel):
    name: str
    level: str  # Beginner / Intermediate / Advanced

class MissingSkill(BaseModel):
    name: str
    why_it_matters: str
    how_to_learn: str

class SkillsReport(BaseModel):
    match_score: int  # من 0 لـ 100
    summary: str
    strong_skills: list[Skill]
    missing_skills: list[MissingSkill]
    suggested_projects: list[str]
    next_steps: list[str]


# ===== الدالة الرئيسية =====
def analyze_skills(profile: str, target_job: str, language: str = "English") -> SkillsReport:
    prompt = f"""You are Masar, an expert career coach for students and
fresh graduates in Jordan and the MENA region.
Analyze the person's profile against their target job.
Be honest, specific, practical, and encouraging.
Write all your answers in {language}, but keep technology and skill names in English.

Target job: {target_job}

Profile:
{profile}
"""
    last_error = None
    for model in MODELS:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=SkillsReport,
                ),
            )
            return response.parsed
        except errors.APIError as e:
            print(f"{model} failed, trying next...")
            last_error = e
    raise last_error

    