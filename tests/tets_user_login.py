"""Тесты для логина пользователя - POST /api/auth/login"""

import pytest
import allure
from api.user_api import UserAPI


@allure.suite("Логин пользователя")
class TestUserLogin:
    """Тесты для авторизации пользователя"""

    @allure.title("Вход под существующим пользователем")
    @allure.description("Проверка успешной авторизации с валидными credentials")
    def test_login_existing_user_success(self, user_credentials):
        """Тест успешного входа существующего пользователя"""
        user_data, access_token_for_cleanup = user_credentials
        
        # Подготавливаем данные для логина
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        
        # Выполняем логин
        response = UserAPI.login_user(login_data)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"
        
        # Проверяем наличие токенов
        assert "accessToken" in response_data, "Отсутствует accessToken в ответе"
        assert "refreshToken" in response_data, "Отсутствует refreshToken в ответе"
        
        # Проверяем данные пользователя
        user = response_data.get("user", {})
        assert user.get("email") == user_data["email"], \
            f"Email не совпадает. Ожидался {user_data['email']}, получен {user.get('email')}"
        assert user.get("name") == user_data["name"], \
            f"Name не совпадает. Ожидался {user_data['name']}, получен {user.get('name')}"

    @allure.title("Вход с неверным логином")
    @allure.description("Проверка, что вход с несуществующим email возвращает ошибку 401")
    def test_login_with_wrong_email_fails(self, user_credentials):
        """Тест входа с неверным email"""
        user_data, access_token_for_cleanup = user_credentials
        
        # Подготавливаем данные с неверным email
        login_data = {
            "email": "wrong_email@test.ru",
            "password": user_data["password"]
        }
        
        # Выполняем логин
        response = UserAPI.login_user(login_data)
        
        # Проверяем код ответа
        assert response.status_code == 401, \
            f"Ожидался код 401 (Unauthorized), получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "email or password are incorrect" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"

    @allure.title("Вход с неверным паролем")
    @allure.description("Проверка, что вход с неверным паролем возвращает ошибку 401")
    def test_login_with_wrong_password_fails(self, user_credentials):
        """Тест входа с неверным паролем"""
        user_data, access_token_for_cleanup = user_credentials
        
        # Подготавливаем данные с неверным паролем
        login_data = {
            "email": user_data["email"],
            "password": "wrong_password_123"
        }
        
        # Выполняем логин
        response = UserAPI.login_user(login_data)
        
        # Проверяем код ответа
        assert response.status_code == 401, \
            f"Ожидался код 401 (Unauthorized), получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "email or password are incorrect" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"
