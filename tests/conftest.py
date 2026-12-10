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

@pytest.fixture()
def created_booking_id(base_url):
    url = f"{base_url}/booking"
    payload = {
        "firstname": "Peter",
        "lastname": "Mat",
        "totalprice": 1254,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        },
        "additionalneeds": "Breakfast"
    }
    response = rq.post(url, json=payload)
    booking_id = response.json()["bookingid"]
    return booking_id