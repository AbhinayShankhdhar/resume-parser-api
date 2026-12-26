from io import BytesIO

from fastapi import FastAPI, HTTPException, UploadFile
from pypdf import PdfReader
from pypdf.errors import PyPdfError

from app.extractor import AIUnavailableError, BadAIReplyError, extract_resume
from app.schemas import Resume

app = FastAPI(title="Resume Parser API")


@app.post("/parse")
def parse_resume(file: UploadFile) -> Resume:
    data = file.file.read()

    if not data.startswith(b"%PDF-"):
        raise HTTPException(status_code=415, detail="Please upload a PDF file.")

    try:
        reader = PdfReader(BytesIO(data))
        text = "\n".join(page.extract_text() for page in reader.pages)
    except PyPdfError:
        raise HTTPException(
            status_code=422,
            detail="This PDF is damaged or cannot be read.",
        )

    if not text.strip():
        raise HTTPException(
            status_code=422,
            detail="No readable text found. The PDF may be a scanned image.",
        )

    try:
        return extract_resume(text)
    except BadAIReplyError:
        raise HTTPException(
            status_code=422,
            detail="Could not extract valid resume data from this PDF.",
        )
    except AIUnavailableError:
        raise HTTPException(
            status_code=503,
            detail="The AI service is unavailable. Please try again later.",
        )