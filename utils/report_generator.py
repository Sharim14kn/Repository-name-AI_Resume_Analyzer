from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(
    file_name,
    email,
    phone,
    ats_score,
    similarity_score,
    grade,
    matched_skills,
    missing_skills,
    strengths,
    weaknesses,
    feedback
):

    doc = SimpleDocTemplate(file_name)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Resume Analyzer Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Email:</b> {email}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Phone:</b> {phone}", styles["BodyText"]))

    story.append(Paragraph(f"<b>ATS Score:</b> {ats_score}%", styles["BodyText"]))
    story.append(Paragraph(f"<b>Similarity:</b> {similarity_score}%", styles["BodyText"]))
    story.append(Paragraph(f"<b>Resume Grade:</b> {grade}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Matched Skills</b>", styles["Heading2"]))

    for skill in matched_skills:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Missing Skills</b>", styles["Heading2"]))

    for skill in missing_skills:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Strengths</b>", styles["Heading2"]))

    for item in strengths:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Weaknesses</b>", styles["Heading2"]))

    for item in weaknesses:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Suggestions</b>", styles["Heading2"]))

    for item in feedback:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    doc.build(story)