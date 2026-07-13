import allure
from helpers.api_helpers import ApiHelpers
from data.test_data import VALID_INGREDIENTS, EMPTY_INGREDIENTS, INVALID_INGREDIENTS

class TestCreateOrder:
    
    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth(self, auth_token):
        response = ApiHelpers.create_order(auth_token, VALID_INGREDIENTS)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "order" in response.json()
        assert "number" in response.json()["order"]
    
    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        response = ApiHelpers.create_order_without_auth(VALID_INGREDIENTS)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "order" in response.json()
        assert "number" in response.json()["order"]
    
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_empty_ingredients(self, auth_token):
        response = ApiHelpers.create_order(auth_token, EMPTY_INGREDIENTS)
        
        assert response.status_code == 400
        assert response.json()["success"] == False
        assert response.json()["message"] == "Ingredient ids must be provided"
    
    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_ingredients(self, auth_token):
        response = ApiHelpers.create_order(auth_token, INVALID_INGREDIENTS)
        
        assert response.status_code == 500
