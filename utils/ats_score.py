def calculate_ats_score(
    email,
    phone,
    matched_skills,
    missing_skills,
    resume_text
):

    score = 0

    # -----------------------
    # Email
    # -----------------------
    if email != "Not Found":
        score += 10

    # -----------------------
    # Phone
    # -----------------------
    if phone != "Not Found":
        score += 10

    # -----------------------
    # Skill Matching
    # -----------------------

    total_skills = len(matched_skills) + len(missing_skills)

    if total_skills > 0:

        score += (len(matched_skills) / total_skills) * 50

    # -----------------------
    # Resume Length
    # -----------------------

    words = len(resume_text.split())

    if words > 300:
        score += 15

    elif words > 150:
        score += 10

    elif words > 80:
        score += 5

    # -----------------------
    # Bonus
    # -----------------------

    keywords = [
        "project",
        "experience",
        "education",
        "skills"
    ]

    for word in keywords:

        if word.lower() in resume_text.lower():

            score += 3

    return round(min(score,100),2)