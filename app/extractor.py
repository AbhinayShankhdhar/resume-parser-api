import logging

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import ValidationError

from app.schemas import Resume

MODEL = "gemini-3.5-flash-lite"
logger = logging.getLogger("uvicorn.error")

load_dotenv()
client = genai.Client(
    http_options=types.HttpOptions(
        timeout=30_000,  # 30 seconds, in milliseconds
        retry_options=types.HttpRetryOptions(attempts=1),
    )
)

PROMPT = """Extract the details from the resume below.
Use only what is written there. Never guess.
If a detail is missing, use null, or an empty list.
Only list real employment under jobs, not projects.

Resume:
"""


class AIUnavailableError(Exception):
    """The AI request failed."""


class BadAIReplyError(Exception):
    """The AI replied, but not in the shape we need."""


def extract_resume(text: str) -> Resume:
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=PROMPT + text,
            config={
                "response_mime_type": "application/json",
                "response_json_schema": Resume.model_json_schema(),
            },
        )
    except Exception as error:
        logger.exception("Gemini request failed")
        raise AIUnavailableError from error

    try:
        return Resume.model_validate_json(response.text or "")
    except ValidationError as error:
        logger.error("Gemini reply had %d schema errors", error.error_count())
        raise BadAIReplyError from error