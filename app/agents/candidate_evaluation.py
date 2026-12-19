from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import CANDIDATE_EVALUATION
import json

client = OpenAI()

def evaluate_candidate(resume_details: dict, jd_analysis: dict) -> str:
    """
    Function to evaluate a candidate based on the extracted resume details and job description analysis.
    """

    prompt = CANDIDATE_EVALUATION.format(resume_details=json.dumps(resume_details), jd_analysis=json.dumps(jd_analysis))

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": prompt},
            ],
            #temperature=0.2,
            #max_tokens=500
        )

        content = response.choices[0].message.content.strip()

        try:
            evaluation_result = json.loads(content)
        except json.JSONDecodeError:
            raise ValueError("Failed to decode JSON from the model's response.")

        print("Candidate Evaluation Result:", evaluation_result)  # Debugging line to print the evaluation result

        return evaluation_result
    except Exception as e:
        print("Error while evaluating candidate:", str(e))
        return {"error": str(e)}