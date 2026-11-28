import os
from dotenv import load_dotenv
from google import genai

# 1. نقرأ المفتاح من ملف .env
load_dotenv()

# 2. نعمل "اتصال" مع Gemini باستخدام المفتاح
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 3. نبعتله سؤال ونستنى الرد
response = client.models.generate_content(
        model="gemini-3.5-flash",
    contents="Introduce yourself in 2 sentences and congratulate me on starting my first AI project!"
)

# 4. نطبع الرد
print(response.text)