import allure
from helpers.api_helpers import ApiHelpers
from data.test_data import VALID_INGREDIENTS

class TestGetOrders:
    
    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_with_auth(self, auth_token):
        ApiHelpers.create_order(auth_token, VALID_INGREDIENTS)
        
        response = ApiHelpers.get_user_orders(auth_token)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "orders" in response.json()
        assert "total" in response.json()
        assert "totalToday" in response.json()
    
    @allure.title("Получение заказов без авторизации")
    def test_get_orders_without_auth(self):
        response = ApiHelpers.get_user_orders_without_auth()
        
        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == "You should be authorised"
