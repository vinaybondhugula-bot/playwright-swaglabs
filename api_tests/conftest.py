import pytest
import uuid
from playwright.sync_api import Playwright


@pytest.fixture
def random_created_user(playwright: Playwright):

    request = playwright.request.new_context()

    url = "https://gorest.co.in/public/v3/users"

    payload = {
        "name": "Delete Test User",
        "email": f"delete_{uuid.uuid4().hex[:8]}@example.com",
        "status": "active"
    }

    headers = {
        "Authorization": "Bearer gorest_SK1PeDf8K84GFJ4suHZYqiMx9AVb7p8KUcTyCMCEwAp3unYDm",
        "Accept": "application/json"
    }

    response = request.post(url, data=payload, headers=headers)

    assert response.status == 201

    user = response.json()

    yield user

    request.dispose()

