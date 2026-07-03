import pandas as pd


def create_chart_data(
    ats_score,
    similarity_score,
    matched_skills,
    missing_skills
):

    data = pd.DataFrame({
        "Category": [
            "ATS Score",
            "Similarity",
            "Matched Skills",
            "Missing Skills"
        ],
        "Value": [
            ats_score,
            similarity_score,
            len(matched_skills),
            len(missing_skills)
        ]
    })

    return data