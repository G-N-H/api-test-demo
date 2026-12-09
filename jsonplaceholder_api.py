import requests

class JSONPlaceholderAPI:
    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"
        self.session = requests.Session()

    def get_user(self, user_id):
        return self.session.get(f"{self.base_url}/users/{user_id}", timeout=10)

    def get_user_posts(self, user_id):
        return self.session.get(f"{self.base_url}/users/{user_id}/posts", timeout=10)

    def create_post(self, title, body, user_id):
        return self.session.post(
            f"{self.base_url}/posts",
            json={"title": title, "body": body, "userId": user_id},
            timeout=10
        )