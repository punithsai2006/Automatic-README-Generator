import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()


def _get_model():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Copy .env.example to .env and set GEMINI_API_KEY, or set the environment variable."
        )
    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.5-flash")


def generate_readme(project_content):
    model = _get_model()

    prompt = f"""
    Analyze the project code below.

    Generate a professional README.md file.

    Include:

    # Project Title

    # Description

    # Features

    # Technologies Used

    # Installation

    # Usage

    # Folder Structure

    # Future Enhancements

    # Contributing

    # License

    Project Code:

    {project_content}
    """

    response = model.generate_content(prompt)

    return response.text