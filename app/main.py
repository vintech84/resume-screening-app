from fastapi import FastAPI,UploadFile
from app.parsepdf import extract_text_from_pdf
from app.agents.resume_extractor import extract_resume_details
from app.agents.jd_extractor import analyze_jd
from app.agents.candidate_evaluation import evaluate_candidate

app = FastAPI()

@app.post("/screening/")
async def screening(file: UploadFile):
    # Read the uploaded PDF file
    pdf_content = await file.read()

    # Extract text from the PDF
    resume_text = extract_text_from_pdf(pdf_content)

    extracted_details = ''

    # print("Resume Text Extracted:", resume_text)  # Debugging line to print the extracted resume text

    # Extract resume details using the resume extractor agent
    extracted_details = extract_resume_details(resume_text)

    jd_text = ""
    with open("app/resources/Job_Description_SSE.pdf", "rb") as jd_file:
        jd_content = jd_file.read()
        jd_text = extract_text_from_pdf(jd_content)

    # Analyze the job description using the JD extractor agent
    jd_analysis = analyze_jd(jd_text)

    # Evaluate the candidate using the candidate evaluation agent
    evaluation_result = evaluate_candidate(extracted_details, jd_analysis)

    return evaluation_result