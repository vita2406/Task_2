import requests
from data.test_data import BASE_URL

class ApiHelpers:
    
    @staticmethod
    def create_user(email, password, name):
        url = f"{BASE_URL}/auth/register"
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        return requests.post(url, json=payload)
    
    @staticmethod
    def login_user(email, password):
        url = f"{BASE_URL}/auth/login"
        payload = {
            "email": email,
            "password": password
        }
        return requests.post(url, json=payload)
    
    @staticmethod
    def update_user(token, email=None, name=None):
        url = f"{BASE_URL}/auth/user"
        headers = {"Authorization": token}
        payload = {}
        if email:
            payload["email"] = email
        if name:
            payload["name"] = name
        return requests.patch(url, json=payload, headers=headers)
    
    @staticmethod
    def create_order(token, ingredients):
        url = f"{BASE_URL}/orders"
        headers = {"Authorization": token}
        return requests.post(url, json=ingredients, headers=headers)
    
    @staticmethod
    def create_order_without_auth(ingredients):
        url = f"{BASE_URL}/orders"
        return requests.post(url, json=ingredients)
    
    @staticmethod
    def get_user_orders(token):
        url = f"{BASE_URL}/orders"
        headers = {"Authorization": token}
        return requests.get(url, headers=headers)
    
    @staticmethod
    def get_user_orders_without_auth():
        url = f"{BASE_URL}/orders"
        return requests.get(url)
    
    @staticmethod
    def delete_user(token):
        url = f"{BASE_URL}/auth/user"
        headers = {"Authorization": token}
        return requests.delete(url, headers=headers)
