import os
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Connect to Gemini
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not API_KEY:
    raise ValueError("Gemini API key is missing. Check your .env file.")

client = genai.Client(api_key=API_KEY)


def debug_code(code, language):

    supported_languages = [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript"
    ]

    if language not in supported_languages:
        return "Please select a supported programming language."

    if not code.strip():
        return "Please enter some code to analyze."

    prompt = f"""
    You are DebugMate AI, an expert programming debugging assistant.

    Analyze the following {language} program.

    CODE:
    {code}

    Provide your answer using these sections:

    1. ERROR DETECTION
    Identify syntax, logical, and possible runtime errors.

    2. ERROR EXPLANATION
    Explain each error in simple beginner-friendly language.

    3. CORRECTED CODE
    Provide the complete corrected program.

    4. WHY THE ERROR OCCURRED
    Explain the reason behind the mistakes.

    5. PREVENTION TIPS
    Give useful tips to avoid similar errors.

    6. LEARNING MODE
    Explain the important programming concept involved.

    Important:
    - If no errors are found, clearly mention that.
    - Never invent errors.
    - Do not claim that code was executed.
    - Keep explanations simple and educational.
    """

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return response.text

    except Exception as error:
        return f"Gemini API Error: {str(error)}"