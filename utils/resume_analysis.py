def analyze_resume(
    ats_score,
    similarity_score,
    email,
    phone,
    matched_skills,
    missing_skills
):

    strengths = []
    weaknesses = []

    # ATS
    if ats_score >= 80:
        strengths.append("High ATS Score")
    else:
        weaknesses.append("Improve ATS Score")

    # Similarity
    if similarity_score >= 70:
        strengths.append("Good Resume Match")
    else:
        weaknesses.append("Improve Resume Similarity")

    # Contact
    if email:
        strengths.append("Email Available")
    else:
        weaknesses.append("Email Missing")

    if phone:
        strengths.append("Phone Number Available")
    else:
        weaknesses.append("Phone Number Missing")

    # Skills
    if len(matched_skills) >= 5:
        strengths.append("Strong Skill Match")

    if len(missing_skills) > 0:
        weaknesses.append(f"{len(missing_skills)} Important Skills Missing")

    return strengths, weaknesses