import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-3.5-flash" 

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
def analyze_skills(profile: str, target_job: str) -> SkillsReport:
    prompt = f"""You are Masar, an expert career coach for students and
fresh graduates in Jordan and the MENA region.
Analyze the person's profile against their target job.
Be honest, specific, practical, and encouraging.

Target job: {target_job}

Profile:
{profile}
"""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=SkillsReport,
        ),
    )
    return response.parsed


# ===== تجربة =====
if __name__ == "__main__":
    my_profile = """
    Fresh graduate in Artificial Intelligence from Jordan (2026).
    Skills: Python, machine learning, data science basics,
    AI agents basics, some computer vision.
    Courses: data science and ML online courses.
    Projects: building an AI career assistant with Gemini API.
    """

    report = analyze_skills(my_profile, "Junior AI Engineer")

    print(f"\nMatch score: {report.match_score}%\n")
    print("Summary:", report.summary, "\n")

    print("Strong skills:")
    for s in report.strong_skills:
        print(f"  - {s.name} ({s.level})")

    print("\nMissing skills:")
    for m in report.missing_skills:
        print(f"  - {m.name}: {m.how_to_learn}")

    print("\nSuggested projects:")
    for p in report.suggested_projects:
        print(f"  - {p}")