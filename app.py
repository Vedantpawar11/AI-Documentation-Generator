import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import time

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="AI Documentation Generator",
    page_icon="📄",
    layout="wide"
)

st.title("AI Software Documentation Generator")
st.write("Generate SRS, User Stories and Software Documentation using AI.")

if not api_key:
    st.error("Gemini API key not found.")
    st.stop()

client = genai.Client(api_key=api_key)

project_name = st.text_input("Enter Project Name")

description = st.text_area(
    "Enter Project Description",
    height=150
)

document_type = st.selectbox(
    "Select Documentation Type",
    [
        "Software Requirement Specification (SRS)",
        "User Stories",
        "Functional Requirements",
        "Non-Functional Requirements",
        "Software Design Documentation"
    ]
)

def generate_documentation(prompt):

    models = [
        "gemini-3.8-flash",
        "gemini-3.5-flash-lite"
    ]

    for model in models:

        for attempt in range(3):

            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                return response.text

            except Exception as e:

                error = str(e)

                if "503" in error or "UNAVAILABLE" in error:
                    time.sleep(2 ** attempt)
                    continue

                if "429" in error or "RESOURCE_EXHAUSTED" in error:
                    time.sleep(5)
                    continue

                raise e

    raise Exception("All available models are temporarily busy. Please try again later.")


if st.button("Generate Documentation"):

    if not project_name.strip() or not description.strip():

        st.warning("Please enter project name and description.")

    else:

        prompt = f"""
        You are an expert software engineer.

        Project Name: {project_name}

        Project Description: {description}

        Generate {document_type}.

        Include:
        1. Introduction
        2. Project Overview
        3. Functional Requirements
        4. Non-Functional Requirements
        5. System Requirements
        6. Detailed Explanation

        Use proper headings and bullet points.
        Generate professional documentation.
        """

        try:

            with st.spinner("AI is generating documentation..."):

                result = generate_documentation(prompt)

            st.success("Documentation Generated Successfully!")

            st.subheader("Generated Documentation")

            st.markdown(result)

            st.download_button(
                "Download Documentation",
                data=result,
                file_name="documentation.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(str(e))





