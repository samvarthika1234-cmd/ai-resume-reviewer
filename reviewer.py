"""
Resume Reviewer — Core Logic
"""

import PyPDF2
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate


class ResumeFeedback(BaseModel):
    score: int
    strengths: list[str]
    improvements: list[str]
    rewrite_tip: str


def extract_text_from_pdf(pdf_path: str) -> str:
    text = ""

    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text.strip()


def review_resume(pdf_path: str, job_role: str) -> ResumeFeedback:

    resume_text = extract_text_from_pdf(pdf_path)

    if not resume_text:
        raise ValueError("Could not extract text from this PDF.")

    prompt = PromptTemplate(
        input_variables=["resume_text", "job_role"],
        template="""
You are a senior technical recruiter.

Analyze the resume against the following job role or job description:

{job_role}

Evaluate:

1. Resume relevance to the role.
2. ATS compatibility.
3. Missing skills compared to the role.
4. Candidate strengths.
5. Areas for improvement.

Provide:

1. Score out of 10.
2. Exactly 2 strengths specific to this resume.
3. Exactly 2 improvements specific to this resume.
4. One rewrite tip.

Avoid generic suggestions.
Mention specific technologies, projects, or skills from the resume.

Return in this exact format:

Score: <number>

Strengths:
- point 1
- point 2

Improvements:
- point 1
- point 2

Rewrite Tip:
<tip>

Resume:
{resume_text}
"""
    )

    llm = ChatOllama(
        model="llama3.2",
        temperature=0
    )

    try:

        formatted_prompt = prompt.format(
            resume_text=resume_text[:6000],
            job_role=job_role
        )

        response = llm.invoke(formatted_prompt)

        text = response.content

        print(text)

        score = 7
        strengths = []
        improvements = []
        rewrite_tip = ""

        lines = text.split("\n")
        mode = None

        for line in lines:

            line = line.strip()

            if line.lower().startswith("score:"):
                try:
                    score = int(line.split(":")[1].strip())
                except:
                    score = 7

            elif "strengths:" in line.lower():
                mode = "strength"

            elif "improvements:" in line.lower():
                mode = "improvement"

            elif "rewrite tip:" in line.lower():
                mode = "rewrite"

            elif line.startswith("-"):

                if mode == "strength":
                    strengths.append(line[1:].strip())

                elif mode == "improvement":
                    improvements.append(line[1:].strip())

            elif mode == "rewrite" and line:
                rewrite_tip += line + " "

        return ResumeFeedback(
            score=score,
            strengths=strengths[:2] if strengths else [
                "Relevant technical skills",
                "Good project experience"
            ],
            improvements=improvements[:2] if improvements else [
                "Add measurable achievements",
                "Improve ATS keywords"
            ],
            rewrite_tip=rewrite_tip.strip()
            if rewrite_tip else
            "Improve resume by adding quantified achievements."
        )

    except Exception as e:
        print("Error:", e)
        raise e