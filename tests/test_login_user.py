import allure
from helpers.api_helpers import ApiHelpers
from data.test_data import VALID_LOGIN_DATA, INVALID_LOGIN_DATA

class TestLoginUser:
    
    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user(self, create_and_delete_user):
        response, _ = create_and_delete_user
        
        login_response = ApiHelpers.login_user(
            VALID_LOGIN_DATA["email"],
            VALID_LOGIN_DATA["password"]
        )
        
        assert login_response.status_code == 200
        assert login_response.json()["success"] == True
        assert login_response.json()["user"]["email"] == VALID_LOGIN_DATA["email"]
        assert "accessToken" in login_response.json()
        assert "refreshToken" in login_response.json()
    
    @allure.title("Логин с неверным логином и паролем")
    def test_login_invalid_credentials(self):
        response = ApiHelpers.login_user(
            INVALID_LOGIN_DATA["email"],
            INVALID_LOGIN_DATA["password"]
        )
        
        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == "email or password are incorrect"
