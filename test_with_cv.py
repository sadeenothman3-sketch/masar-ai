from cv_reader import read_cv
from skills_analyzer import analyze_skills

# 1. نقرأ الـ CV
cv_text = read_cv("private/my_cv.pdf")

# 2. نحلله مقابل الوظيفة الحلم
report = analyze_skills(cv_text, "Junior AI Engineer")

# 3. نعرض النتيجة
print(f"\nMatch score: {report.match_score}%\n")
print("Summary:", report.summary, "\n")

print("Strong skills:")
for s in report.strong_skills:
    print(f"  - {s.name} ({s.level})")

print("\nMissing skills:")
for m in report.missing_skills:
    print(f"  - {m.name}: {m.why_it_matters}")

print("\nNext steps:")
for step in report.next_steps:
    print(f"  - {step}")
    