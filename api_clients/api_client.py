import pytest
import requests

@pytest.fixture(scope="session")
def api_client():
    """Fixture to create a configured API client"""
    client = requests.Session()
    client.headers.update({"Content-Type": "application/json"})
    yield client
    client.close()  # Clean up after tests

@pytest.fixture
def test_context():
    """Fixture to share data between steps"""
    return {}