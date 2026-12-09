def test_get_user(api_client):
    response = api_client.get_user(2)
    # 打印服务器返回内容
    print(f"\n[API] Requesting user ID: 2")
    print(f"[API] Response Status: {response.status_code}")
    print(f"[API] Response Body: {response.json()}")
    assert response.status_code == 200
    assert response.json()["id"] == 2

def test_get_user_posts(api_client):
    response = api_client.get_user_posts(1)
    
    data = response.json()
    print(f"\n[API] Test: Get Posts by User ID")
    print(f"[API] Status Code: {response.status_code}")
    print(f"[API] Total posts returned: {len(data)}")
    print(f"[API] First post title: {data[0]['title']}")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_get_non_existent_user(api_client):
    response = api_client.get_user(999)
    
    data = response.json()
    print(f"\n[API] Test: Get Non-Existent User (ID: 999)")
    print(f"[API] Status Code: {response.status_code}")
    print(f"[API] Error Message: {data}")
    assert response.status_code == 404

def test_create_post(api_client):
    title = "My Test Post"
    body = "This is a test body"
    user_id = 1

    response = api_client.create_post(title, body, user_id)
    data = response.json()

    print(f"\n[API] Test: Create Post")
    print(f"[API] Status Code: {response.status_code}")
    print(f"[API] Returned Title: {data['title']}")

    assert response.status_code == 201
    assert data["title"] == title
    assert data["userId"] == user_id