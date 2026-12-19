import streamlit as st
import requests

st.title("Resume Screening App")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:

    st.write("Processing the uploaded PDF file...", uploaded_file.name)

    if st.button("Extract Resume Details"):
        # Send the uploaded PDF file to the FastAPI backend for processing
        response = requests.post("http://localhost:8000/screening/", files={"file": uploaded_file})

        if response.status_code == 200:
            extracted_details = response.json()
            st.write("Extracted Resume Details:")
            st.json(extracted_details)
        else:
            st.error("Error occurred while processing the resume.")
