import pytest
from api.jsonplaceholder_api import JSONPlaceholderAPI

@pytest.fixture(scope="session")
def api_client():
    return JSONPlaceholderAPI()