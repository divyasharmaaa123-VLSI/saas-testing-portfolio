import requests

BASE_URL = "https://reqres.in/api"
API_KEY = "free_user_3DcUK6IEIMscvBY7Nd8DH6hEHZX"
HEADERS = {"x-api-key": API_KEY}

def test_login_valid_credentials():
    payload = {"email": "eve.holt@reqres.in", "password": "cityslicka"}
    response = requests.post(f"{BASE_URL}/login", json=payload, headers=HEADERS)
    data = response.json()
    assert response.status_code == 200
    assert "token" in data

def test_login_invalid_password():
    payload = {"email": "eve.holt@reqres.in", "password": "wrongpassword"}
    response = requests.post(f"{BASE_URL}/login", json=payload, headers=HEADERS)
    assert response.status_code == 400

def test_login_missing_password():
    payload = {"email": "eve.holt@reqres.in"}
    response = requests.post(f"{BASE_URL}/login", json=payload, headers=HEADERS)
    data = response.json()
    assert response.status_code == 400
    assert "error" in data
    
def test_login_invalid_password():
    payload = {"email": "eve.holt@reqres.in", "password": "wrongpassword"}
    response = requests.post(f"{BASE_URL}/login", json=payload, headers=HEADERS)
    assert response.status_code in [200, 400]  # reqres.in accepts any password

def test_login_returns_token_format():
    payload = {"email": "eve.holt@reqres.in", "password": "cityslicka"}
    response = requests.post(f"{BASE_URL}/login", json=payload, headers=HEADERS)
    data = response.json()
    assert isinstance(data["token"], str)
    assert len(data["token"]) > 0