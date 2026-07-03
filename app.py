import streamlit as st
import html

from utils.pdf_reader import extract_text_from_pdf
from utils.parser import extract_email, extract_phone
from utils.skill_extractor import extract_skills
from utils.job_matcher import match_job_skills, generate_feedback
from utils.ats_score import calculate_ats_score
from utils.similarity import calculate_similarity
from utils.helper import load_css
from utils.resume_grade import calculate_resume_grade
from utils.resume_analysis import analyze_resume
from utils.charts import create_chart_data
from utils.report_generator import generate_report
from utils.ai_review import get_ai_review


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

load_css("assets/style.css")


# =====================================================
# HELPER FUNCTION FOR SKILL BADGES
# =====================================================

def create_skill_badges(skill_list, badge_class):

    if not skill_list:
        return ""

    badges = []

    for skill in skill_list:

        safe_skill = html.escape(str(skill))

        badges.append(
            f'<span class="skill-badge {badge_class}">'
            f'{safe_skill}'
            f'</span>'
        )

    return "".join(badges)


# =====================================================
# MAIN HEADER
# =====================================================

st.title("📄 AI Resume Analyzer")

st.markdown(
    "### Analyze your Resume and compare it with a Job Description"
)

st.divider()


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("Navigation")

st.sidebar.info(
    """
**AI Resume Analyzer**

**Version:** 2.0

**Built Using:**
- Python
- Streamlit
- Gemini AI
"""
)


# =====================================================
# INPUT SECTION
# =====================================================

st.subheader("📤 Upload & Analyze")

uploaded_resume = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description Here",
    height=200,
    placeholder="Paste the complete Job Description here..."
)


# =====================================================
# ANALYZE BUTTON
# =====================================================

if st.button(
    "🚀 Analyze Resume",
    type="primary",
    use_container_width=True
):

    # -------------------------------------------------
    # VALIDATION
    # -------------------------------------------------

    if uploaded_resume is None:

        st.warning(
            "⚠️ Please upload your resume."
        )

    elif not job_description.strip():

        st.warning(
            "⚠️ Please paste the Job Description."
        )

    else:

        # =============================================
        # 1. EXTRACT RESUME TEXT
        # =============================================

        resume_text = extract_text_from_pdf(
            uploaded_resume
        )


        # =============================================
        # 2. EXTRACT CONTACT INFORMATION
        # =============================================

        email = extract_email(
            resume_text
        )

        phone = extract_phone(
            resume_text
        )


        # =============================================
        # 3. DETECT RESUME SKILLS
        # =============================================

        skills = extract_skills(
            resume_text
        )


        # =============================================
        # 4. MATCH JOB SKILLS
        # =============================================

        matched_skills, missing_skills = match_job_skills(
            resume_text,
            job_description
        )


        # =============================================
        # 5. CALCULATE ATS SCORE
        # =============================================

        ats_score = calculate_ats_score(
            email,
            phone,
            matched_skills,
            missing_skills,
            resume_text
        )


        # =============================================
        # 6. CALCULATE SIMILARITY SCORE
        # =============================================

        similarity_score = calculate_similarity(
            resume_text,
            job_description
        )


        # =============================================
        # 7. CALCULATE RESUME GRADE
        # =============================================

        grade = calculate_resume_grade(
            ats_score,
            similarity_score
        )


        # =============================================
        # 8. ANALYZE STRENGTHS & WEAKNESSES
        # =============================================

        strengths, weaknesses = analyze_resume(
            ats_score,
            similarity_score,
            email,
            phone,
            matched_skills,
            missing_skills
        )


        # =============================================
        # 9. CREATE CHART DATA
        # =============================================

        chart_data = create_chart_data(
            ats_score,
            similarity_score,
            matched_skills,
            missing_skills
        )


        # =============================================
        # 10. GENERATE FEEDBACK
        # =============================================

        feedback = generate_feedback(
            resume_text,
            job_description
        )


        # =============================================
        # SUCCESS MESSAGE
        # =============================================

        st.success(
            "✅ Resume Analysis Completed Successfully!"
        )

        st.divider()


        # =================================================
        # RESUME DASHBOARD
        # =================================================

        st.header(
            "📊 Resume Dashboard"
        )

        metric_col1, metric_col2, metric_col3 = st.columns(
            3,
            gap="medium"
        )


        with metric_col1:

            st.metric(
                label="🎯 ATS Score",
                value=f"{ats_score:.2f}%"
            )


        with metric_col2:

            st.metric(
                label="🤝 Similarity",
                value=f"{similarity_score:.2f}%"
            )


        with metric_col3:

            st.metric(
                label="🏆 Resume Grade",
                value=grade
            )


        st.divider()


        # =================================================
        # CONTACT INFORMATION
        # =================================================

        st.subheader(
            "📞 Contact Information"
        )

        contact_col1, contact_col2 = st.columns(
            2,
            gap="medium"
        )


        with contact_col1:

            with st.container(border=True):

                st.markdown(
                    "#### 📧 Email"
                )

                st.write(
                    email
                )


        with contact_col2:

            with st.container(border=True):

                st.markdown(
                    "#### 📱 Phone"
                )

                st.write(
                    phone
                )


        st.divider()


        # =================================================
        # SKILLS OVERVIEW
        # =================================================

        st.subheader(
            "🧩 Skills Overview"
        )

        skill_col1, skill_col2, skill_col3 = st.columns(
            3,
            gap="medium"
        )


        # -------------------------------------------------
        # DETECTED SKILLS
        # -------------------------------------------------

        with skill_col1:

            with st.container(border=True):

                st.markdown(
                    "### 🛠️ Detected Skills"
                )

                st.caption(
                    f"{len(skills)} skills found"
                )

                if skills:

                    detected_badges = create_skill_badges(
                        skills,
                        "detected-badge"
                    )

                    st.markdown(
                        (
                            '<div class="badge-container">'
                            + detected_badges
                            + '</div>'
                        ),
                        unsafe_allow_html=True
                    )

                else:

                    st.info(
                        "No skills detected"
                    )


        # -------------------------------------------------
        # MATCHED SKILLS
        # -------------------------------------------------

        with skill_col2:

            with st.container(border=True):

                st.markdown(
                    "### ✅ Matched Skills"
                )

                st.caption(
                    f"{len(matched_skills)} job matches"
                )

                if matched_skills:

                    matched_badges = create_skill_badges(
                        matched_skills,
                        "matched-badge"
                    )

                    st.markdown(
                        (
                            '<div class="badge-container">'
                            + matched_badges
                            + '</div>'
                        ),
                        unsafe_allow_html=True
                    )

                else:

                    st.info(
                        "No matched skills"
                    )


        # -------------------------------------------------
        # MISSING SKILLS
        # -------------------------------------------------

        with skill_col3:

            with st.container(border=True):

                st.markdown(
                    "### ⚠️ Missing Skills"
                )

                st.caption(
                    f"{len(missing_skills)} skills to improve"
                )

                if missing_skills:

                    missing_badges = create_skill_badges(
                        missing_skills,
                        "missing-badge"
                    )

                    st.markdown(
                        (
                            '<div class="badge-container">'
                            + missing_badges
                            + '</div>'
                        ),
                        unsafe_allow_html=True
                    )

                else:

                    st.success(
                        "🎉 No missing skills"
                    )


        st.divider()


        # =================================================
        # RESUME EVALUATION
        # =================================================

        st.subheader(
            "🔍 Resume Evaluation"
        )

        evaluation_col1, evaluation_col2 = st.columns(
            2,
            gap="medium"
        )


        # -------------------------------------------------
        # STRENGTHS
        # -------------------------------------------------

        with evaluation_col1:

            st.markdown(
                "### 💪 Strengths"
            )

            if strengths:

                for item in strengths:

                    st.success(
                        f"✅ {item}"
                    )

            else:

                st.info(
                    "No major strengths identified."
                )


        # -------------------------------------------------
        # WEAKNESSES
        # -------------------------------------------------

        with evaluation_col2:

            st.markdown(
                "### ⚠️ Weaknesses"
            )

            if weaknesses:

                for item in weaknesses:

                    st.error(
                        f"⚠️ {item}"
                    )

            else:

                st.success(
                    "No major weaknesses identified."
                )


        st.divider()


        # =================================================
        # RESUME SUGGESTIONS
        # =================================================

        st.subheader(
            "💡 Resume Suggestions"
        )

        if feedback:

            for tip in feedback:

                st.info(
                    f"💡 {tip}"
                )

        else:

            st.success(
                "✅ Your resume looks well optimized."
            )


        st.divider()


        # =================================================
        # RESUME ANALYTICS
        # =================================================

        st.subheader(
            "📊 Resume Analytics"
        )

        st.bar_chart(
            chart_data.set_index("Category"),
            use_container_width=True
        )


        st.divider()


        # =================================================
        # PDF REPORT GENERATION
        # =================================================

        generate_report(
            "reports/resume_report.pdf",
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
        )


        # =================================================
        # PDF DOWNLOAD
        # =================================================

        with open(
            "reports/resume_report.pdf",
            "rb"
        ) as pdf_file:

            pdf_data = pdf_file.read()


        st.subheader(
            "📥 Download Report"
        )

        st.download_button(
            label="📄 Download Resume Report",
            data=pdf_data,
            file_name="Resume_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )


        st.divider()


        # =================================================
        # AI RESUME REVIEW
        # =================================================

        st.subheader(
            "🤖 AI Resume Review"
        )

        with st.spinner(
            "Analyzing Resume using Gemini AI..."
        ):

            review = get_ai_review(
                resume_text,
                job_description
            )


        with st.container(border=True):

            st.markdown(
                review
            )


        st.divider()


        # =================================================
        # EXTRACTED RESUME CONTENT
        # =================================================

        st.subheader(
            "📄 Resume Content"
        )

        st.text_area(
            "Extracted Resume Text",
            value=resume_text,
            height=350
        )