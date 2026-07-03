import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()


def get_ai_review(resume_text, job_description):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "❌ Gemini API Key not found. Please check your .env file."

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
You are an ATS Resume Expert.

Analyze the resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Rules:
- Keep the response under 100 words.
- Use only bullet points.
- Do NOT explain in detail.
- Give practical suggestions only.

Format:

Overall Score: X/10

Strengths:
• Point 1
• Point 2
• Point 3

Improvements:
• Point 1
• Point 2
• Point 3

Recommendation:
One short sentence.
"""

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"❌ AI Review Error: {str(e)}"