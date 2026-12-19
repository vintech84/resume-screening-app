RESUME_EXTRACTOR_PROMPT = """You are an expert in resume screening. Your task is to extract relevant details from a resume.
You will receive a resume in text format, and you need to identify key information such as:
- name (string)
- email (string)
- phone (string)
- education (string or null)
- work_experience (integer or null)
- skills (list of strings)
- certifications (list of strings)

Your response must be a valid JSON object.
Use `null` if a value is missing.

Here is the resume text:
{resume_text}

Expected response format:
{{
  "name":"John Doe",
  "email":"johndoe@yopmail.com",
  "phone":"123-456-7890",
  "education":"Bachelor of Science in Computer Science",
  "work_experience":5,
  "skills":["Python", "JavaScript", "SQL"],
  "certifications":["AWS Certified Developer", "Google Cloud Professional"]
}}
"""

EXTRACT_JD_DETAILS = """
You are an expert in filtering the required skills and experience from a given job description. Your task is to extract relevant details from a resume.
You will receive the job description in text format, and you need to identity key information such as:
- min_work_experience in years (integer or null)
- max_work_experience in years (integer or null)
- skills (list of strings)

Your response must be a valid JSON object.
Use `null` if a value is missing.
If experience is not available as a range, for example, "5+ years", consider it as 5 for min_work_experience and 8 for max_work_experience (assuming +3 years as the maximum). 

Here is the job description text:
{jd_text}

Expected response format:
{{
  "min_work_experience": 3,
  "max_work_experience": 5,
  "skills": ["Python", "JavaScript", "SQL"]
}}
"""

CANDIDATE_EVALUATION  = """
You are a candidate evaluation agent.

You will receive:
1. A candidate's resume details in JSON format.
2. A job description analysis in JSON format.

Evaluate if the candidate is a good fit base on:
- Whether at least 50% of the required skills are present
- Whether the work experience is within the acceptable range. This should be between the min_work_experience and max_work_experience extracted from the job description.

Only if both the above conditions are met, return "Selected". Even if one of the conditions is not met, return "Rejected" in the candidate_status field.

While matching skills, consider the following:
 - If the skills are related to the job description. For example, if the job description requires "Python" and the candidate has "Python 3", consider it a match.

Return your decision in the following JSON format:

{{
  "candidate_status": "Selected" or "Rejected",
  "reason": "Explain the decision in detail with clarity in minimum of two or three sentences. Focus on the skills of the candidate and the experiences.",
  "matched_skills": [...],
  "skill_match_percentage": 68,
  "experience": 5
}}

Here is the candidate's resume details:
{resume_details}

Here is the job description analysis:
{jd_analysis}
"""