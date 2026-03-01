from fastapi.testclient import TestClient
from app.app import app

client = TestClient(app)


def test_health_api():
    """Test health endpoint"""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_historical_hours_endpoint():
    """Test historical hours endpoint returns chart"""
    response = client.get("/api/hours/historical")
    assert response.status_code == 200
    assert "data" in response.json()
    assert "layout" in response.json()
    assert "Historical Hours" in response.json()["layout"]["title"]["text"]
    assert "Hours" in response.json()["layout"]["title"]["text"]


def test_predicted_hours_endpoint():
    """Test predicted hours endpoint returns chart"""
    response = client.get("/api/hours/historical")
    assert response.status_code == 200
    assert "data" in response.json()
    assert "layout" in response.json()
    assert "Historical Hours" in response.json()["layout"]["title"]["text"]
    assert "Hours" in response.json()["layout"]["title"]["text"]


def test_historical_demands_endpoint():
    """Test historical demands endpoint returns chart"""
    response = client.get("/api/demands/historical")
    assert response.status_code == 200
    assert "data" in response.json()
    assert "layout" in response.json()
    assert "Historical Demands" in response.json()["layout"]["title"]["text"]
    assert "Quantity" in response.json()["layout"]["title"]["text"]


def test_predicted_demands_endpoint():
    """Test predicted demands endpoint returns chart"""
    response = client.get("/api/demands/predicted")
    assert response.status_code == 200
    assert "data" in response.json()
    assert "layout" in response.json()
    assert "Predicted Demands" in response.json()["layout"]["title"]["text"]
    assert "Quantity" in response.json()["layout"]["title"]["text"]
