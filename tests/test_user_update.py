"""Тесты для изменения данных пользователя - PATCH /api/auth/user"""

import pytest
import allure
from api.user_api import UserAPI
from helpers.data_generator import generate_random_email, generate_random_string


@allure.suite("Изменение данных пользователя")
class TestUserUpdate:
    """Тесты для изменения данных пользователя"""

    @allure.title("Изменить email с авторизацией")
    @allure.description("Проверка успешного изменения email авторизованным пользователем")
    def test_update_email_with_auth_success(self, created_user):
        """Тест успешного изменения email с авторизацией"""
        user_data, access_token, refresh_token = created_user
        
        # Новый email
        new_email = generate_random_email()
        update_payload = {"email": new_email}
        
        # Изменяем email
        headers = {"Authorization": access_token}
        response = UserAPI.get_user_info(access_token)  # Используем endpoint для обновления
        
        # Для изменения нужен PATCH запрос
        import requests
        from urls import USER_INFO
        response = requests.patch(USER_INFO, json=update_payload, headers=headers)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"
        
        # Проверяем, что email изменился
        user = response_data.get("user", {})
        assert user.get("email") == new_email, \
            f"Email не изменился. Ожидался {new_email}, получен {user.get('email')}"

    @allure.title("Изменить name с авторизацией")
    @allure.description("Проверка успешного изменения имени авторизованным пользователем")
    def test_update_name_with_auth_success(self, created_user):
        """Тест успешного изменения name с авторизацией"""
        user_data, access_token, refresh_token = created_user
        
        # Новое имя
        new_name = generate_random_string(10)
        update_payload = {"name": new_name}
        
        # Изменяем name
        headers = {"Authorization": access_token}
        import requests
        from urls import USER_INFO
        response = requests.patch(USER_INFO, json=update_payload, headers=headers)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"
        
        # Проверяем, что name изменился
        user = response_data.get("user", {})
        assert user.get("name") == new_name, \
            f"Name не изменился. Ожидался {new_name}, получен {user.get('name')}"

    @allure.title("Изменить password с авторизацией")
    @allure.description("Проверка успешного изменения пароля авторизованным пользователем")
    def test_update_password_with_auth_success(self, created_user):
        """Тест успешного изменения password с авторизацией"""
        user_data, access_token, refresh_token = created_user
        
        # Новый пароль
        new_password = generate_random_string(12)
        update_payload = {"password": new_password}
        
        # Изменяем password
        headers = {"Authorization": access_token}
        import requests
        from urls import USER_INFO
        response = requests.patch(USER_INFO, json=update_payload, headers=headers)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"
        
        # Проверяем, что можем войти с новым паролем
        login_payload = {
            "email": user_data["email"],
            "password": new_password
        }
        login_response = UserAPI.login_user(login_payload)
        assert login_response.status_code == 200, \
            f"Не удалось войти с новым паролем. Код: {login_response.status_code}"

    @allure.title("Изменить данные без авторизации")
    @allure.description("Проверка, что изменение данных без авторизации возвращает ошибку 401")
    def test_update_user_without_auth_fails(self, user_data):
        """Тест изменения данных без авторизации"""
        # Пытаемся изменить email без токена
        new_email = generate_random_email()
        update_payload = {"email": new_email}
        
        import requests
        from urls import USER_INFO
        response = requests.patch(USER_INFO, json=update_payload)
        
        # Проверяем код ответа
        assert response.status_code == 401, \
            f"Ожидался код 401 (Unauthorized), получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "You should be authorised" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"
