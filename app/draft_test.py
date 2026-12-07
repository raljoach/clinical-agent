from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_draft_valid_notes_returns_200():
    response = client.post(
        "/draft",
        json={"encounter_notes": "Patient presents with mild fever for 2 days."}
    )
    assert response.status_code == 200
    data = response.json()
    assert "summary" in data
    assert "sections" in data
    assert "warnings" in data

def test_draft_empty_or_whitespace_returns_422():
    for bad_input in ["", "   ", None]:
        response = client.post("/draft", json={"encounter_notes": bad_input})
        assert response.status_code == 422