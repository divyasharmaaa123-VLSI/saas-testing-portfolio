import requests

BASE_URL = "https://reqres.in/api"
API_KEY = "free_user_3DcUK6IEIMscvBY7Nd8DH6hEHZX"
HEADERS = {"x-api-key": API_KEY}

def test_get_users_status_code():
    response = requests.get(f"{BASE_URL}/users?page=1", headers=HEADERS)
    assert response.status_code == 200

def test_get_users_returns_data():
    response = requests.get(f"{BASE_URL}/users?page=1", headers=HEADERS)
    data = response.json()
    assert "data" in data
    assert len(data["data"]) > 0

def test_get_single_user():
    response = requests.get(f"{BASE_URL}/users/1", headers=HEADERS)
    data = response.json()
    assert response.status_code == 200
    assert data["data"]["id"] == 1

def test_get_nonexistent_user_returns_404():
    response = requests.get(f"{BASE_URL}/users/9999", headers=HEADERS)
    assert response.status_code == 404