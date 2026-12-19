from openai import OpenAI
from dotenv import load_dotenv
import os
from app.prompts import EXTRACT_JD_DETAILS
import json

client = OpenAI()

def analyze_jd(text:str) -> str:
    """
    Funtion to analyze the extracted text from a job description using OpenAI's API
    """

    prompt = EXTRACT_JD_DETAILS.format(jd_text=text)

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
            extracted_details = json.loads(content)
        except json.JSONDecodeError:
            raise ValueError("Failed to decode JSON from the model's response.")

        print("Extracted JD Details:", extracted_details)  # Debugging line to print the extracted JD details

        return extracted_details
    except Exception as e:
        print("Error while analyzing job description:", str(e))
        return {"error": str(e)}