# Restful-Booker API – QA Portfolio Project

![API Tests](https://github.com/piotrem89/restful-booker-api-testing/actions/workflows/api-tests.yml/badge.svg)

End-to-end QA portfolio project demonstrating test planning, manual API testing in Postman, and automated REST API validation in Python using `pytest` and `requests`.

**Target System:** [Restful-Booker API](https://restful-booker.herokuapp.com)

---

## Project Architecture

```text
restful-booker-api-testing/
├── .github/workflows/
│   └── api-tests.yml                               # GitHub Actions CI pipeline + HTML report artifact
├── docs/
│   ├── TEST_PLAN.md                                # Test scope, strategy, entry/exit criteria, risk analysis
│   └── TEST_CASES.md                               # Structured test cases covering Ping, Auth, and full CRUD
├── postman/
│   └── Restful-Booker-API.postman_collection.json  # Postman collection with dynamic variables & JS assertions
├── tests/
│   ├── conftest.py                                 # Pytest fixtures (base_url, auth_token, created_booking_id)
│   ├── test_ping.py                                # Health check smoke test
│   ├── test_auth.py                                # Authentication positive & negative tests
│   └── test_booking.py                             # Full CRUD & negative validation test suite
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Tech Stack & Standards

* **Documentation:** ISTQB®-aligned Test Plan and Traceable Test Cases (`TC_PING`, `TC_AUTH`, `TC_BOOK`, `TC_UPDATE`, `TC_DELETE`).
* **Manual & Automated API Testing:** Postman (Collection Runner, environment variables `{{authToken}}` / `{{bookingId}}`, Chai.js assertions).
* **Test Automation:** Python 3.12, `pytest`, `requests`, `pytest-html`.
* **CI/CD:** GitHub Actions executing the full suite on every push/PR to `main` and archiving self-contained HTML reports.

---

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/piotrem89/restful-booker-api-testing.git
   cd restful-booker-api-testing
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the test suite:**
   ```bash
   pytest -v
   ```

5. **Generate an HTML test report:**
   ```bash
   pytest -v --html=reports/report.html --self-contained-html
   ```

---

## Identified API Defects (`@pytest.mark.xfail`)

During testing against REST API best practices and expected input validation rules, five backend defects were identified and documented using `@pytest.mark.xfail` to preserve strict specification assertions without breaking CI builds:

| Test Case ID | Endpoint | Scenario | Expected | Actual API Behavior |
| :--- | :--- | :--- | :--- | :--- |
| `TC_BOOK_002` | `POST /booking` | Missing mandatory `lastname` field | `400 Bad Request` | Returns `500 Internal Server Error` |
| `TC_BOOK_003` | `POST /booking` | String passed in numeric `totalprice` | `400 Bad Request` | Returns `200 OK` with `"totalprice": null` |
| `TC_BOOK_004` | `POST /booking` | Non-ISO date format (`DD-MM-YYYY`) | `400 Bad Request` | Returns `200 OK` and accepts malformed dates |
| `TC_UPDATE_004` | `PUT /booking/{id}` | `checkout` date earlier than `checkin` | `400 Bad Request` | Returns `200 OK` without date range validation |
| `TC_UPDATE_006` | `PATCH /booking/{id}` | String passed in numeric `totalprice` | `400 Bad Request` | Returns `200 OK` with `"totalprice": null` |