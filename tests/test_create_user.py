import pytest
import allure
from helpers.api_helpers import ApiHelpers
from data.test_data import VALID_USER_DATA

class TestCreateUser:
    
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        email = "unique_test_2026@yandex.ru"
        password = "TestPassword123"
        name = "UniqueUser"
        
        response = ApiHelpers.create_user(email, password, name)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert response.json()["user"]["email"] == email
        assert response.json()["user"]["name"] == name
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        
        token = response.json().get("accessToken")
        if token:
            ApiHelpers.delete_user(token)
    
    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, create_and_delete_user):
        response, _ = create_and_delete_user
        
        response2 = ApiHelpers.create_user(
            VALID_USER_DATA["email"],
            VALID_USER_DATA["password"],
            VALID_USER_DATA["name"]
        )
        
        assert response2.status_code == 403
        assert response2.json()["success"] == False
        assert response2.json()["message"] == "User already exists"
    
    @allure.title("Создание пользователя без обязательных полей")
    @pytest.mark.parametrize("email, password, name, expected_message", [
        (None, "TestPassword123", "TestUser", "Email, password and name are required fields"),
        ("test@yandex.ru", None, "TestUser", "Email, password and name are required fields"),
        ("test@yandex.ru", "TestPassword123", None, "Email, password and name are required fields")
    ])
    def test_create_user_without_required_fields(self, email, password, name, expected_message):
        response = ApiHelpers.create_user(email, password, name)
        
        assert response.status_code == 403
        assert response.json()["success"] == False
        assert response.json()["message"] == expected_message
