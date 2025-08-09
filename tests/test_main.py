import json
from app import create_app

def test_analyze_route():
    app = create_app()
    client = app.test_client()

    response = client.post("/analyze", json={"text": "I love cloud engineering!"})
    assert response.status_code == 200

    data = response.get_json()
    assert data["original_text"] == "I love cloud engineering!"
    assert data["word_count"] == 4
    assert data["character_count"] == 25
