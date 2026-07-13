import allure
from helpers.api_helpers import ApiHelpers
from data.test_data import UPDATE_USER_DATA

class TestUpdateUser:
    
    @allure.title("Обновление данных пользователя с авторизацией")
    def test_update_user_with_auth(self, auth_token):
        response = ApiHelpers.update_user(
            auth_token,
            email=UPDATE_USER_DATA["email"],
            name=UPDATE_USER_DATA["name"]
        )
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert response.json()["user"]["email"] == UPDATE_USER_DATA["email"]
        assert response.json()["user"]["name"] == UPDATE_USER_DATA["name"]
    
    @allure.title("Обновление данных пользователя без авторизации")
    def test_update_user_without_auth(self):
        response = ApiHelpers.update_user(
            None,
            email=UPDATE_USER_DATA["email"],
            name=UPDATE_USER_DATA["name"]
        )
        
        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == "You should be authorised"
