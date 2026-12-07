import requests as rq

def test_ping_health_check(base_url):
    """TC_PING_001 - Health Check"""
    url = f"{base_url}/ping"
    response = rq.get(url)

    assert response.status_code == 201
    assert response.text == "Created"
    assert "Content-Type" in response.headers
    assert response.elapsed.total_seconds() < 2.0