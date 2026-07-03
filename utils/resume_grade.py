def calculate_resume_grade(ats_score, similarity_score):

    average = (ats_score + similarity_score) / 2

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B+"

    elif average >= 60:
        return "B"

    elif average >= 50:
        return "C"

    else:
        return "Needs Improvement"