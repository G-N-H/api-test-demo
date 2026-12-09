import json
import os
import requests

# 这里以 智谱 为例
API_KEY = os.getenv("LLM_API_KEY")  # 用环境变量
API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

PROMPT = """
你是一个测试工程师。请为 JSONPlaceholder 生成测试用例，覆盖两个接口：
GET /users/{id}：3 条正向（200）+ 3 条反向（404），覆盖最小/最大有效 ID、刚好越界、远越界、非法 ID。
输出 JSON 数组，每个元素包含：case_name, method, endpoint, user_id, payload, expected_status。
只输出 JSON。
"""

def generate_cases():
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
    "model": "glm-5.4",
    "messages": [{"role": "user", "content": PROMPT}],
    "temperature": 0.2,
}

    """#查看API报错情况
    resp = requests.post(API_URL, headers=headers, json=payload, timeout=30)
    print("Status:", resp.status_code)
    print("Response:", resp.text)   # 👈 加这一行
    resp.raise_for_status()
    """
    resp = requests.post(API_URL, headers=headers, json=payload, timeout=120)
    resp.raise_for_status()
    content = resp.json()["choices"][0]["message"]["content"]

    # 去掉可能出现的 markdown 代码块标记
    content = content.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    cases = json.loads(content)

    os.makedirs("data", exist_ok=True)
    with open("data/ai_generated_cases.json", "w", encoding="utf-8") as f:
        json.dump(cases, f, ensure_ascii=False, indent=2)

    print(f"Generated {len(cases)} cases -> data/ai_generated_cases.json")

if __name__ == "__main__":
    generate_cases()