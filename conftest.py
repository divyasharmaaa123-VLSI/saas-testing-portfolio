import pytest
import requests

BASE_URL = "https://reqres.in/api"
API_KEY = "free_user_3DcUK6IEIMscvBY7Nd8DH6hEHZX"
HEADERS = {"x-api-key": API_KEY}

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def headers():
    return HEADERS

@pytest.fixture
def session():
    s = requests.Session()
    s.headers.update(HEADERS)
    yield s
    s.close()