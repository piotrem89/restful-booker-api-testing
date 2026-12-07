import pytest
import requests as rq

@pytest.fixture()
def base_url():
    return "https://restful-booker.herokuapp.com"

@pytest.fixture()

def auth_token(base_url):
    url = f"{base_url}/auth"
    payload = {
        "username": "admin",
        "password": "password123"
    }
    response = rq.post(url, json=payload)
    token = response.json().get("token")
    return token