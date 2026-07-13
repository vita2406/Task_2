BASE_URL = "https://stellarburgers.education-services.ru/api"

VALID_USER_DATA = {
    "email": "testuser_2026@yandex.ru",
    "password": "TestPassword123",
    "name": "TestUser"
}

VALID_LOGIN_DATA = {
    "email": "testuser_2026@yandex.ru",
    "password": "TestPassword123"
}

INVALID_LOGIN_DATA = {
    "email": "wrong@yandex.ru",
    "password": "WrongPassword"
}

UPDATE_USER_DATA = {
    "name": "UpdatedUser",
    "email": "updateduser_2026@yandex.ru"
}

# ИСПРАВЛЕННЫЕ ID ИНГРЕДИЕНТОВ (из реального ответа API)
VALID_INGREDIENTS = {
    "ingredients": [
        "61c0c5a71d1f82001bdaaa6c",  # Краторная булка N-200i
        "61c0c5a71d1f82001bdaaa6d"   # Флюоресцентная булка R2-D3
    ]
}

EMPTY_INGREDIENTS = {
    "ingredients": []
}

INVALID_INGREDIENTS = {
    "ingredients": ["invalid_hash_123"]
}
