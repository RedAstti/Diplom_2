"""Тесты для регистрации пользователя - POST /api/auth/register"""

import pytest
import allure
from api.user_api import UserAPI


@allure.suite("Создание пользователя")
class TestUserCreate:
    """Тесты для создания/регистрации пользователя"""

    @allure.title("Создать уникального пользователя")
    @allure.description("Проверка успешной регистрации пользователя с валидными уникальными данными")
    def test_create_unique_user_success(self, user_data):
        """Тест успешного создания уникального пользователя"""
        response = UserAPI.create_user(user_data)
        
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
        
        # Cleanup - удаляем созданного пользователя
        access_token = response_data.get("accessToken")
        if access_token:
            with allure.step("Удаление тестового пользователя"):
                UserAPI.delete_user(access_token)

    @allure.title("Создать пользователя, который уже зарегистрирован")
    @allure.description("Проверка, что при попытке создать пользователя с существующим email возвращается ошибка")
    def test_create_duplicate_user_fails(self, created_user):
        """Тест создания дубликата пользователя"""
        user_data, access_token, refresh_token = created_user
        
        # Пытаемся создать пользователя с тем же email
        response = UserAPI.create_user(user_data)
        
        # Проверяем код ответа
        assert response.status_code == 403, \
            f"Ожидался код 403 (Forbidden), получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "User already exists" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"

    @allure.title("Создать пользователя без обязательного поля email")
    @allure.description("Проверка, что без поля email запрос возвращает ошибку")
    def test_create_user_without_email_fails(self, user_data):
        """Тест создания пользователя без email"""
        # Удаляем обязательное поле email
        del user_data["email"]
        
        response = UserAPI.create_user(user_data)
        
        # Проверяем код ответа
        assert response.status_code == 403, \
            f"Ожидался код 403, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "Email, password and name are required fields" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"

    @allure.title("Создать пользователя без обязательного поля password")
    @allure.description("Проверка, что без поля password запрос возвращает ошибку")
    def test_create_user_without_password_fails(self, user_data):
        """Тест создания пользователя без password"""
        # Удаляем обязательное поле password
        del user_data["password"]
        
        response = UserAPI.create_user(user_data)
        
        # Проверяем код ответа
        assert response.status_code == 403, \
            f"Ожидался код 403, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "Email, password and name are required fields" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"

    @allure.title("Создать пользователя без обязательного поля name")
    @allure.description("Проверка, что без поля name запрос возвращает ошибку")
    def test_create_user_without_name_fails(self, user_data):
        """Тест создания пользователя без name"""
        # Удаляем обязательное поле name
        del user_data["name"]
        
        response = UserAPI.create_user(user_data)
        
        # Проверяем код ответа
        assert response.status_code == 403, \
            f"Ожидался код 403, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "Email, password and name are required fields" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"
