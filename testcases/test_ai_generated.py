import json
import pytest

with open("data/ai_generated_cases.json", "r", encoding="utf-8") as f:
    ai_cases = json.load(f)

@pytest.mark.parametrize("case", ai_cases, ids=[c["case_name"] for c in ai_cases])
def test_ai_generated_user_api(api_client, case):
    response = api_client.get_user(case["user_id"])
    print(f"\n[AI Case] {case['case_name']}")
    print(f"[AI Case] user_id={case['user_id']}, expected={case['expected_status']}, actual={response.status_code}")
    assert response.status_code == case["expected_status"]