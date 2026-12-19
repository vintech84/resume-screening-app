from openai import OpenAI

import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

api_key = os.getenv("OPENAI_API_KEY")
if api_key and ("YOUR-API-KEY-HERE" in api_key or "<YOUR" in api_key):
    load_dotenv(env_path, override=True)
    api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

def extract_resume_details(resume_text: str) -> dict:

    if api_key:
        print("OpenAI API key loaded:", f"{api_key[:3]}...{api_key[-4:]}")
    else:
        print("OpenAI API key is not loaded")

    from app.prompts import RESUME_EXTRACTOR_PROMPT

    prompt = RESUME_EXTRACTOR_PROMPT.format(resume_text=resume_text)

    # print("Prompt sent to OpenAI API:", prompt) 

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt},
        ],
        #temperature=0.2,
        #max_tokens=500
    )

    # print("OpenAI API response:", response)  # Debugging line to print the entire response

    # Extract the content from the response
    content = response.choices[0].message.content.strip()

    # Convert the JSON string to a Python dictionary
    import json
    try:
        extracted_details = json.loads(content)
    except json.JSONDecodeError:
        raise ValueError("Failed to decode JSON from the model's response.")

    print("Extracted Resume Details:", extracted_details)  # Debugging line to print the extracted resume details
   
    return extracted_details


