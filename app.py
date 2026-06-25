import os
import tempfile
import streamlit as st
from reviewer import review_resume

# -----------------------------------
# Page Settings
# -----------------------------------
st.set_page_config(
    page_title="AI Resume Reviewer",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------------
# Title and Description
# -----------------------------------
st.title("🤖 AI Resume Reviewer")

st.write(
    "Upload your resume and provide a target job role or job description "
    "to receive AI-powered recruiter feedback."
)

st.caption(
    "Enter a target role (e.g., AI ML Developer) or paste the complete job description."
)

# -----------------------------------
# Job Role / Job Description Input
# -----------------------------------
job_role = st.text_area(
    "Target Job Role / Job Description",
    placeholder="Paste the complete job description here or enter a role such as AI ML Developer",
    height=200
)

# -----------------------------------
# Upload Resume
# -----------------------------------
uploaded_file = st.file_uploader(
    "Upload your resume (PDF only)",
    type=["pdf"]
)

# -----------------------------------
# Review Resume
# -----------------------------------
if uploaded_file is not None:

    if st.button(
        "🔍 Review My Resume",
        disabled=not job_role.strip()
    ):

        with st.spinner("Analyzing resume... Please wait..."):

            # Save uploaded PDF temporarily
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as tmp:

                tmp.write(uploaded_file.read())
                tmp_path = tmp.name

            try:
                # Get AI Feedback
                feedback = review_resume(tmp_path, job_role)

                st.success("AI analysis completed successfully!")

                # -----------------------------------
                # Overall Score
                # -----------------------------------
                st.subheader("⭐ Overall Score")

                st.metric(
                    "Resume Score",
                    f"{feedback.score}/10"
                )

                # -----------------------------------
                # ATS Match Score
                # -----------------------------------
                ats_score = feedback.score * 10

                st.subheader("📊 ATS Match Score")

                st.progress(ats_score / 100)

                st.write(f"ATS Match: {ats_score}%")

                # -----------------------------------
                # Strengths
                # -----------------------------------
                st.subheader("✅ Strengths")

                for item in feedback.strengths:
                    st.success(item)

                # -----------------------------------
                # Improvements
                # -----------------------------------
                st.subheader("🔧 Areas to Improve")

                for item in feedback.improvements:
                    st.warning(item)

                # -----------------------------------
                # Missing Skills
                # -----------------------------------
                st.subheader("📌 Missing Skills")

                if job_role:

                    role = job_role.lower()

                    if "data" in role:
                        st.info(
                            "Possible missing skills: Machine Learning, Pandas, NumPy, Scikit-Learn"
                        )

                    elif "ai" in role:
                        st.info(
                            "Possible missing skills: TensorFlow, PyTorch, NLP, Deep Learning"
                        )

                    elif "java" in role:
                        st.info(
                            "Possible missing skills: Spring Boot, REST APIs, Hibernate"
                        )

                    elif "vlsi" in role:
                        st.info(
                            "Possible missing skills: Verilog, SystemVerilog, UVM, Cadence Tools"
                        )

                    else:
                        st.info(
                            "Add more role-specific skills and keywords."
                        )

                # -----------------------------------
                # Rewrite Tip
                # -----------------------------------
                st.subheader("✍️ Rewrite Tip")

                st.info(feedback.rewrite_tip)

            except Exception as e:
                st.error(
                    f"Could not process the resume: {e}"
                )

            finally:
                os.unlink(tmp_path)

# -----------------------------------
# Footer
# -----------------------------------
st.markdown("---")

st.caption(
    "Built using Streamlit + Ollama + Llama 3.2 + Python"
)