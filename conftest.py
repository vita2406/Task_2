import pytest
from helpers.api_helpers import ApiHelpers
from data.test_data import VALID_USER_DATA

@pytest.fixture
def create_and_delete_user():
    response = ApiHelpers.create_user(
        VALID_USER_DATA["email"],
        VALID_USER_DATA["password"],
        VALID_USER_DATA["name"]
    )
    token = response.json().get("accessToken")
    
    yield response, token
    
    if token:
        ApiHelpers.delete_user(token)

@pytest.fixture
def auth_token():
    response = ApiHelpers.create_user(
        VALID_USER_DATA["email"],
        VALID_USER_DATA["password"],
        VALID_USER_DATA["name"]
    )
    token = response.json().get("accessToken")
    
    yield token
    
    if token:
        ApiHelpers.delete_user(token)
