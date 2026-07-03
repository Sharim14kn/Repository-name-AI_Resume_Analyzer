import pandas as pd


def extract_skills(resume_text):

    skills_df = pd.read_csv("data/skills.csv")

    skills = skills_df["Skill"].tolist()

    found_skills = []

    resume_text = resume_text.lower()

    for skill in skills:

        if skill.lower() in resume_text:

            found_skills.append(skill)

    return sorted(set(found_skills))

def missing_skills(resume, jd):

    resume=resume.lower()

    jd=jd.lower()

    resume_words=set(resume.split())

    jd_words=set(jd.split())

    missing=list(jd_words-resume_words)

    return missing[:20]