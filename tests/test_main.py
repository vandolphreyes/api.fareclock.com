import pytest
from fastapi.testclient import TestClient
from main import app
import os
from unittest.mock import patch, MagicMock



@pytest.fixture
def client():
    return TestClient(app)

def test_read_main(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "FareClock API is running"}

def test_create_worker(client):
    with patch('repositories.create_worker') as mock_create:
        mock_create.return_value = {"id": "123", "name": "John Doe"}
        
        response = client.post("/workers/", json={"name": "John Doe"})
        assert response.status_code == 201
        assert response.json()["name"] == "John Doe"
        assert response.json()["id"] == "123"

def test_create_shift_valid(client):
    with patch('repositories.create_shift') as mock_create, \
         patch('services.validate_shift') as mock_validate:
        
        mock_validate.return_value = 8.0
        mock_create.return_value = {
            "id": "456",
            "worker_id": "123",
            "start_datetime": "2023-10-27T09:00:00+00:00",
            "end_datetime": "2023-10-27T17:00:00+00:00",
            "duration": 8.0
        }

        shift_data = {
            "worker_id": "123",
            "start_datetime": "2023-10-27T09:00:00+00:00",
            "end_datetime": "2023-10-27T17:00:00+00:00"
        }
        response = client.post("/shifts/", json=shift_data)
        assert response.status_code == 201
        assert response.json()["duration"] == 8.0

def test_create_shift_too_long(client):
    shift_data = {
        "worker_id": "123",
        "start_datetime": "2023-10-27T00:00:00+00:00",
        "end_datetime": "2023-10-27T13:00:00+00:00" # 13 hours
    }
    response = client.post("/shifts/", json=shift_data)
    assert response.status_code == 400
    assert "exceed 12 hours" in response.json()["detail"]
