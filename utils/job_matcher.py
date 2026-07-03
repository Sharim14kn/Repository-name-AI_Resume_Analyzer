import pandas as pd
from utils.similarity import calculate_similarity
# from utils.job_matcher import match_job_skills, generate_feedback


def match_job_skills(resume_text, job_description):

    skills_df = pd.read_csv("data/skills.csv")

    skills = skills_df["Skill"].tolist()

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    matched = []
    missing = []

    for skill in skills:

        skill_lower = skill.lower()

        if skill_lower in job_description:

            if skill_lower in resume_text:
                matched.append(skill)
            else:
                missing.append(skill)

    return matched, missing


def generate_feedback(resume, jd):

    feedback = []

    score = calculate_similarity(resume, jd)

    if score < 60:
        feedback.append("Increase keyword matching with Job Description.")

    if "project" not in resume.lower():
        feedback.append("Add Projects Section.")

    if "github" not in resume.lower():
        feedback.append("Add GitHub Profile.")

    if "linkedin" not in resume.lower():
        feedback.append("Add LinkedIn Profile.")

    if "certification" not in resume.lower() and "certificate" not in resume.lower():
        feedback.append("Mention Certifications.")

    if "experience" not in resume.lower():
        feedback.append("Add Internship or Experience section if applicable.")

    if len(feedback) == 0:
        feedback.append("Excellent Resume! Keep it up.")

    return feedback