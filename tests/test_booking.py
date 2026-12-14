from http.cookiejar import Cookie

import requests as rq
import pytest

from tests.conftest import auth_token


def test_get_all_booking_ids(base_url):
    """TC_BOOK_GET_001 - Get all booking IDs"""
    url = f"{base_url}/booking"
    response = rq.get(url)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert isinstance(response_data, list)
    assert len(response_data) > 0
    assert "bookingid" in response_data[0]
    assert isinstance(response_data[0]["bookingid"], int)


def test_get_booking_by_id(base_url):
    """TC_BOOK_GET_002 - Get booking by ID"""
    list_response = rq.get(f"{base_url}/booking")
    booking_id = list_response.json()[0]["bookingid"]

    url = f"{base_url}/booking/{booking_id}"
    response = rq.get(url)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2
    assert "Content-Type" in response.headers
    assert {"firstname", "lastname", "totalprice", "depositpaid", "bookingdates"}.issubset(response_data.keys())
    assert {"checkin", "checkout"}.issubset(response_data["bookingdates"].keys())


def test_get_booking_by_non_existing_id(base_url):
    """TC_BOOK_GET_003 - Get booking by non existing ID"""
    url = f"{base_url}/booking/999999"
    response = rq.get(url)

    assert response.status_code == 404
    assert response.elapsed.total_seconds() < 2
    assert "Content-Type" in response.headers
    assert "Not Found" in response.text


def test_get_booking_by_firstname(base_url):
    """TC_BOOK_GET_004 - Get booking with a specific firstname"""
    url = f"{base_url}/booking?firstname=Sally"
    response = rq.get(url)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2
    assert "Content-Type" in response.headers
    assert isinstance(response_data, list)
    assert "bookingid" in response_data[0]
    assert isinstance(response_data[0]["bookingid"], int)


def test_get_booking_by_non_existing_firstname(base_url):
    """TC_BOOK_GET_005 - Get booking with non existing firstname"""
    url = f"{base_url}/booking?firstname=InvalidFirstName"
    response = rq.get(url)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2
    assert "Content-Type" in response.headers
    assert response_data == []


def test_create_booking_success(base_url):
    """TC_BOOK_001 - Create new booking with valid data"""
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
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2
    assert "Content-Type" in response.headers
    assert "bookingid" in response_data
    assert isinstance(response_data["bookingid"], int)
    assert response_data["booking"] == payload


@pytest.mark.xfail(reason="Known API bug: Restful-Booker returns 500 instead of 400 on missing required fields")
def test_create_booking_missing_required_field(base_url):
    """TC_BOOK_002 - Create new booking with missing required fields"""
    url = f"{base_url}/booking"
    payload = {
        "firstname": "Jim",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        },
        "additionalneeds": "Breakfast"
    }
    response = rq.post(url, json=payload)

    assert response.status_code == 400
    assert response.elapsed.total_seconds() < 2
    assert "Content-Type" in response.headers


@pytest.mark.xfail(reason="Known API defect: Restful-Booker returns 200 with null totalprice instead of 400 on invalid data type")
def test_create_booking_invalid_data_type(base_url):
    """TC_BOOK_003 - Create new booking with invalid data types"""
    url = f"{base_url}/booking"
    payload = {
        "firstname": "Peter",
        "lastname": "Mat",
        "totalprice": "one hundred",
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        },
        "additionalneeds": "Breakfast"
    }
    response = rq.post(url, json=payload)

    assert response.status_code == 400
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers


@pytest.mark.xfail(reason="Known API defect: Restful-Booker returns 200 instead of 400 on non-ISO date format")
def test_create_booking_invalid_date_format(base_url):
    """TC_BOOK_004 - Create booking with invalid date format"""
    url = f"{base_url}/booking"
    payload = {
        "firstname": "Peter",
        "lastname": "Mat",
        "totalprice": 1254,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "01-01-2026",
            "checkout": "07-01-2026"
        },
        "additionalneeds": "Breakfast"
    }
    response = rq.post(url, json=payload)

    assert response.status_code == 400
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers


def test_full_update_booking_success(base_url, auth_token, created_booking_id):
    """TC_UPDATE_001 - Full update booking with valid auth token"""
    url = f"{base_url}/booking/{created_booking_id}"
    payload = {
        "firstname": "Anna",
        "lastname": "Mag",
        "totalprice": 1300,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-01-02",
            "checkout": "2026-01-08"
        },
        "additionalneeds": "Balcony"
    }
    headers = {"Cookie": f"token={auth_token}"}
    response = rq.put(url, json=payload, headers=headers)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert response_data == payload


def test_full_update_booking_invalid_token(base_url, created_booking_id):
    """TC_UPDATE_002 - Full update booking with invalid auth token"""
    url = f"{base_url}/booking/{created_booking_id}"
    payload = {
        "firstname": "Anna",
        "lastname": "Mag",
        "totalprice": 1300,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-01-02",
            "checkout": "2026-01-08"
        },
        "additionalneeds": "Balcony"
    }
    headers = {"Cookie": "token=invalid_token"}
    response = rq.put(url, json=payload, headers=headers)

    assert response.status_code == 403
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert response.text == "Forbidden"


def test_full_update_booking_without_token(base_url, created_booking_id):
    """TC_UPDATE_003 - Full update booking without auth token"""
    url = f"{base_url}/booking/{created_booking_id}"
    payload = {
        "firstname": "Anna",
        "lastname": "Mag",
        "totalprice": 1300,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-01-02",
            "checkout": "2026-01-08"
        },
        "additionalneeds": "Balcony"
    }
    response = rq.put(url, json=payload)

    assert response.status_code == 403
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert response.text == "Forbidden"


@pytest.mark.xfail(reason="Known API defect: Restful-Booker returns 200 instead of 400 when checkout date is before checkin date")
def test_full_update_booking_invalid_dates(base_url, auth_token, created_booking_id):
    """TC_UPDATE_004 - Full update booking with checkout date before checkin date"""
    url = f"{base_url}/booking/{created_booking_id}"
    payload = {
        "firstname": "Anna",
        "lastname": "Mag",
        "totalprice": 1300,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-01-07",
            "checkout": "2026-01-01"
        },
        "additionalneeds": "Balcony"
    }
    headers = {"Cookie": f"token={auth_token}"}
    response = rq.put(url, json=payload, headers=headers)

    assert response.status_code == 400
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert response.text == "Bad Request"


def test_partial_update_booking_success(base_url, auth_token, created_booking_id):
    """TC_UPDATE_005 - Partial update booking (first name only)"""
    url = f"{base_url}/booking/{created_booking_id}"
    payload = {"firstname": "James"}
    headers = {"Cookie": f"token={auth_token}"}
    response = rq.patch(url, json=payload, headers=headers)
    response_data = response.json()

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert response_data["firstname"] == "James"
    assert response_data["lastname"] == "Mat"
    assert response_data["totalprice"] == 1254
    assert response_data["depositpaid"] is True
    assert response_data["bookingdates"]["checkin"] == "2026-01-01"
    assert response_data["bookingdates"]["checkout"] == "2026-01-05"
    assert response_data["additionalneeds"] == "Breakfast"


@pytest.mark.xfail(reason="Known API defect: Restful-Booker returns 200 with null totalprice instead of 400 on invalid data type")
def test_partial_update_booking_invalid_data_type(base_url, auth_token, created_booking_id):
    """TC_UPDATE_006 - Partial update with invalid data type"""
    url = f"{base_url}/booking/{created_booking_id}"
    payload = {"totalprice": "invalid"}
    headers = {"Cookie": f"token={auth_token}"}
    response = rq.patch(url, json=payload, headers=headers)

    assert response.status_code == 400
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert response.text == "Bad Request"


def test_delete_booking_invalid_token(base_url, created_booking_id):
    """TC_DELETE_001 - Delete booking with invalid auth token"""
    url = f"{base_url}/booking/{created_booking_id}"
    headers = {"Cookie": "token=invalid_token"}
    response = rq.delete(url, headers=headers)

    assert response.status_code == 403
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert "Forbidden" in response.text


def test_delete_booking_without_token(base_url, created_booking_id):
    """TC_DELETE_002 - Delete booking without auth token"""
    url = f"{base_url}/booking/{created_booking_id}"
    response = rq.delete(url)

    assert response.status_code == 403
    assert response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in response.headers
    assert "Forbidden" in response.text


def test_delete_booking_success_and_verify(base_url, auth_token, created_booking_id):
    """TC_DELETE_003 - Delete booking with valid auth token
        TC_DELETE_004 - Verify booking is removed after deletion"""
    url = f"{base_url}/booking/{created_booking_id}"
    headers = {"Cookie": f"token={auth_token}"}
    delete_response = rq.delete(url, headers=headers)

    assert delete_response.status_code == 201
    assert delete_response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in delete_response.headers
    assert "Created" in delete_response.text

    get_response = rq.get(url)

    assert get_response.status_code == 404
    assert get_response.elapsed.total_seconds() < 2.0
    assert "Content-Type" in get_response.headers
    assert "Not Found" in get_response.text