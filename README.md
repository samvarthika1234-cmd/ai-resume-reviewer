🤖 AI Resume Reviewer using Ollama & Llama 3.2

«Upload your PDF resume and receive AI-powered recruiter feedback instantly. The application analyzes your resume for ATS compatibility, strengths, improvements, and role-specific recommendations.»

---

🚀 Features

- 📄 Upload PDF resumes
- 🤖 AI-powered resume analysis using Llama 3.2
- ⭐ Overall Resume Score
- 📊 ATS Match Score
- ✅ Resume Strengths Identification
- 🔧 Suggestions for Improvement
- 📌 Role-Specific Missing Skills Detection
- ✍️ Resume Rewrite Recommendations

---

🛠️ Technologies Used

- Python
- Streamlit
- Ollama
- Llama 3.2
- PyPDF2
- LangChain
- Pydantic

---

🧠 How it Works

1. User uploads a PDF resume.
2. Resume text is extracted using PyPDF2.
3. User enters a target job role or complete job description.
4. Llama 3.2 analyzes the resume against the given role.
5. The application displays:
   - Resume Score
   - ATS Match Score
   - Strengths
   - Areas to Improve
   - Missing Skills
   - Rewrite Tips

---

📁 Project Structure

resume-reviewer/
│
├── app.py
├── reviewer.py
├── requirements.txt
└── README.md

---

🚀 Run Locally

pip install -r requirements.txt
streamlit run app.py

Make sure Ollama is installed and running:

ollama run llama3.2

---

📸 Application Screenshots

Home Page

(Add screenshot here)

Resume Upload Page

(Add screenshot here)

Analysis Results

(Add screenshot here)

---

📚 Concepts Learned

- Large Language Models (LLMs)
- Prompt Engineering
- Resume Parsing
- ATS Evaluation
- PDF Text Extraction
- Streamlit UI Development
- LangChain Integration

---

🔮 Future Enhancements

- Support DOCX resumes
- Resume Keyword Highlighting
- Download Analysis Report as PDF
- Resume-Job Matching Percentage
- Multi-language Support

---

👩‍💻 Author

Samvarthika Munimadugu