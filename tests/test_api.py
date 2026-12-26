from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_rejects_file_that_is_not_a_pdf():
    response = client.post("/parse", files={"file": ("photo.png", b"not a pdf")})

    assert response.status_code == 415

