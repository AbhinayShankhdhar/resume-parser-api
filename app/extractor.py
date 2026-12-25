from dotenv import load_dotenv
from google import genai

from app.schemas import Resume

USE_FAKE_AI = True
MODEL = "gemini-3.8-flash"

load_dotenv()
client = genai.Client()

PROMPT = """Extract the details from the resume below.
Use only what is written there. Never guess.
If a detail is missing, use null, or an empty list.
Only list real employment under jobs, not projects.

Resume:
"""


def extract_resume(text: str) -> Resume:
    if USE_FAKE_AI:
        return Resume(
            name="Test Person",
            email=None,
            skills=["Python", "SQL"],
            education=[],
            jobs=[],
        )

    interaction = client.interactions.create(
        model=MODEL,
        input=PROMPT + text,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Resume.model_json_schema(),
        },
        store=False,
    )
    return Resume.model_validate_json(interaction.output_text)