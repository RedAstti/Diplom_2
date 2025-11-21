"""Тесты для создания заказа - POST /api/orders"""

import pytest
import allure
from api.order_api import OrderAPI
from helpers.data_generator import generate_order_data


@allure.suite("Создание заказа")
class TestOrderCreate:
    """Тесты для создания заказа"""

    @allure.title("Создать заказ с авторизацией и ингредиентами")
    @allure.description("Проверка успешного создания заказа авторизованным пользователем с ингредиентами")
    def test_create_order_with_auth_and_ingredients_success(self, created_user, ingredients):
        """Тест успешного создания заказа с авторизацией"""
        user_data, access_token, refresh_token = created_user
        
        # Берем несколько ингредиентов для заказа
        selected_ingredients = ingredients[:3]
        order_data = generate_order_data(selected_ingredients)
        
        # Создаем заказ с авторизацией
        response = OrderAPI.create_order(order_data, access_token)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"
        
        # Проверяем наличие данных заказа
        assert "order" in response_data, "Отсутствует order в ответе"
        order = response_data.get("order", {})
        assert "number" in order, "Отсутствует номер заказа"
        
        # Проверяем название заказа (если есть)
        assert "name" in response_data, "Отсутствует name в ответе"

    @allure.title("Создать заказ без авторизации, но с ингредиентами")
    @allure.description("Проверка создания заказа без авторизации (по документации должно работать)")
    def test_create_order_without_auth_with_ingredients(self, ingredients):
        """Тест создания заказа без авторизации"""
        # Берем несколько ингредиентов для заказа
        selected_ingredients = ingredients[:2]
        order_data = generate_order_data(selected_ingredients)
        
        # Создаем заказ без авторизации
        response = OrderAPI.create_order(order_data, access_token=None)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"

    @allure.title("Создать заказ с ингредиентами")
    @allure.description("Проверка создания заказа с несколькими ингредиентами")
    def test_create_order_with_ingredients_success(self, created_user, ingredients):
        """Тест создания заказа с ингредиентами"""
        user_data, access_token, refresh_token = created_user
        
        # Берем разные ингредиенты
        selected_ingredients = ingredients[1:4]
        order_data = generate_order_data(selected_ingredients)
        
        # Создаем заказ
        response = OrderAPI.create_order(order_data, access_token)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"

    @allure.title("Создать заказ без ингредиентов")
    @allure.description("Проверка, что создание заказа без ингредиентов возвращает ошибку 400")
    def test_create_order_without_ingredients_fails(self, created_user):
        """Тест создания заказа без ингредиентов"""
        user_data, access_token, refresh_token = created_user
        
        # Создаем заказ без ингредиентов
        order_data = generate_order_data([])
        
        response = OrderAPI.create_order(order_data, access_token)
        
        # Проверяем код ответа
        assert response.status_code == 400, \
            f"Ожидался код 400 (Bad Request), получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is False, \
            f"Ожидалось 'success': false, получено {response_data}"
        
        # Проверяем сообщение об ошибке
        assert "Ingredient ids must be provided" in response_data.get("message", ""), \
            f"Неверное сообщение об ошибке: {response_data.get('message')}"

    @allure.title("Создать заказ с неверным хешем ингредиентов")
    @allure.description("Проверка, что создание заказа с невалидными ID ингредиентов возвращает ошибку 500")
    def test_create_order_with_invalid_ingredients_fails(self, created_user):
        """Тест создания заказа с неверным хешем ингредиентов"""
        user_data, access_token, refresh_token = created_user
        
        # Создаем заказ с невалидными ID ингредиентов
        invalid_ingredients = ["invalid_hash_123", "wrong_ingredient_456"]
        order_data = generate_order_data(invalid_ingredients)
        
        response = OrderAPI.create_order(order_data, access_token)
        
        # Проверяем код ответа
        assert response.status_code == 500, \
            f"Ожидался код 500 (Internal Server Error), получен {response.status_code}"
