# API & UI Automation Testing Framework

A demo automation testing project built with Python, Pytest, Requests, and Playwright. It covers API testing, UI end-to-end testing, and AI-assisted test case generation, with a clean layered structure and CLI execution.

## Tech Stack

- Python 3.12
- Pytest
- Requests (API testing)
- Playwright (UI testing)
- Pytest-HTML (reporting)
- LLM API (Zhipu GLM) for AI-assisted test case generation

## Project Structure

```text
.
├── api/
│   ├── __init__.py
│   └── jsonplaceholder_api.py      # Encapsulated API client (Session, base_url, timeout)
├── ai_generator/
|   ├── __init__.py
│   └── generate_cases.py           # Calls LLM API to generate test cases (JSON)
├── data/
│   └── ai_generated_cases.json     # AI-generated test cases (consumed by parametrize)
├── testcases/
│   ├── __init__.py
│   ├── test_api_jsonplaceholder.py # Hand-written API tests (GET + POST)
│   ├── test_ai_generated.py        # Runs AI-generated cases via parametrize
│   └── test_ui_saucedemo.py        # UI end-to-end test (Playwright)
├── conftest.py                     # Shared fixture: api_client
├── pytest.ini                      # Test paths and reporting configuration
├── .gitignore
└── README.md