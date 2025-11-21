"""Тесты для получения заказов пользователя - GET /api/orders"""

import pytest
import allure
from api.order_api import OrderAPI
from helpers.data_generator import generate_order_data


@allure.suite("Получение заказов пользователя")
class TestGetUserOrders:
    """Тесты для получения заказов конкретного пользователя"""

    @allure.title("Получить заказы авторизованного пользователя")
    @allure.description("Проверка получения списка заказов с авторизацией")
    def test_get_orders_with_auth_success(self, created_user, ingredients):
        """Тест успешного получения заказов с авторизацией"""
        user_data, access_token, refresh_token = created_user
        
        # Создаем заказ для пользователя
        selected_ingredients = ingredients[:2]
        order_data = generate_order_data(selected_ingredients)
        create_response = OrderAPI.create_order(order_data, access_token)
        
        assert create_response.status_code == 200, \
            f"Не удалось создать заказ. Код: {create_response.status_code}"
        
        # Получаем список заказов
        response = OrderAPI.get_user_orders(access_token)
        
        # Проверяем код ответа
        assert response.status_code == 200, \
            f"Ожидался код 200, получен {response.status_code}"
        
        # Проверяем структуру ответа
        response_data = response.json()
        assert response_data.get("success") is True, \
            f"Ожидалось 'success': true, получено {response_data}"
        
        # Проверяем наличие заказов
        assert "orders" in response_data, "Отсутствует orders в ответе"
        orders = response_data.get("orders", [])
        assert len(orders) > 0, "Список заказов пуст"
        
        # Проверяем наличие total и totalToday
        assert "total" in response_data, "Отсутствует total в ответе"
        assert "totalToday" in response_data, "Отсутствует totalToday в ответе"

    @allure.title("Получить заказы без авторизации")
    @allure.description("Проверка, что получение заказов без авторизации возвращает ошибку 401")
    def test_get_orders_without_auth_fails(self):
        """Тест получения заказов без авторизации"""
        # Пытаемся получить заказы без токена
        import requests
        from urls import ORDER_LIST
        response = requests.get(ORDER_LIST)
        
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
