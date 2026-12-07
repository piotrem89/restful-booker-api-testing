import requests as rq

def test_generate_auth_token_success(base_url):
    """TC_AUTH_001 - Generate auth token with valid data"""
    url = f"{base_url}/auth"
    payload = {
        "username": "admin",
        "password": "password123"
    }
    response = rq.post(url,json=payload)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2.0
    assert "token" in response_data
    assert isinstance(response_data["token"], str)
    assert len(response_data["token"]) > 0

def test_generate_auth_token_invalid_credentials(base_url):
    """TC_AUTH_002 - Generate auth token with invalid data"""
    url = f"{base_url}/auth"
    payload = {
        "username": "admin",
        "password": "wrong_password"
    }
    response = rq.post(url, json=payload)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert "reason" in response_data
    assert response_data["reason"] == "Bad credentials"
    assert "token" not in response_data