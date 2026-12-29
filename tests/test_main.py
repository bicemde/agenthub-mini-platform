
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


@patch("app.main.generate_response")
def test_research(mock_generate):
    mock_generate.return_value = (
        "AI-powered workflow automation helps businesses "
        "automate repetitive tasks and improve efficiency."
    )

    response = client.post(
        "/research",
        json={"topic": "AI-powered workflow automation"}
    )

    assert response.status_code == 200
    assert response.json()["topic"] == "AI-powered workflow automation"
    assert response.json()["answer"] == (
        "AI-powered workflow automation helps businesses "
        "automate repetitive tasks and improve efficiency."
    )

    mock_generate.assert_called_once()


def test_research_invalid_topic():
    response = client.post(
        "/research",
        json={"topic": "error"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid research topic"


@patch("app.main.generate_response")
def test_research_llm_failure(mock_generate):
    mock_generate.side_effect = Exception("API unavailable")

    response = client.post(
        "/research",
        json={"topic": "AI-powered workflow automation"}
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "The AI service could not process the request."
    )


def test_research_short_topic():
    response = client.post(
        "/research",
        json={"topic": "AI"}
    )

    assert response.status_code == 422
