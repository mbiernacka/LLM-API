from fastapi.testclient import TestClient
from app.main import app

# 1. Create a virtual test client based on our FastAPI app
# This allows us to test the API without actually starting the Uvicorn server
client = TestClient(app)

def test_analyze_endpoint_returns_correct_structure():
    # 2. Prepare the fake payload exactly as a Front-End developer would send it
    payload = {
        "text" : "The waiter was pretty rude and the food was cold."
    }
    
    # 3. Send a POST request to the /analyze endpoint with the payload
    response = client.post("/analyze", json=payload)
    
    # 4. Assertions (The actual testing part)
    # Check if the server responded with 200 OK (Success)
    assert response.status_code == 200
     
    # Extract the JSON response from the response
    data = response.json()
    
    # Check if the response contains all the keys promised by our Pydantic schema
    assert "sentiment" in data
    assert "keywords" in data
    assert "suggested_reply" in data
    
    # Since we know the input text is negative, we can assert that the sentiment is indeed negative
    assert data["sentiment"] == "negative"
    
def test_analyze_endpoint_handles_empty_text():
    # 1. Prepare a payload with empty text
    payload = {
        "text": "   "  # Only spaces
    }   
    
    # 2. Send a POST request to the /analyze endpoint with the payload
    response = client.post("/analyze", json=payload)
    
    # 3. Assertions
    # We EXPECT the server to block this and return a 400 Bad Request error
    assert response.status_code == 400
    
    # We also check if the API returns our exact, polite error message
    assert response.json()["detail"] == "Input text cannot be empty."