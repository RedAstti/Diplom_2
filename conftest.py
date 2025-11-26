"""Фикстуры для тестов API"""

import pytest
import allure
from api.user_api import UserAPI
from api.order_api import OrderAPI
from helpers.data_generator import generate_user_data, generate_order_data


@pytest.fixture
def user_data():
    """
    Фикстура для генерации данных пользователя
    
    :return: словарь с данными пользователя
    """
    return generate_user_data()


@pytest.fixture
def created_user():
    """
    Фикстура для создания пользователя перед тестом и удаления после
    
    :return: tuple (user_data, access_token, refresh_token)
    """
    user_data = generate_user_data()
    
    # Создаем пользователя
    response = UserAPI.create_user(user_data)
    
    if response.status_code != 200:
        pytest.fail(f"Не удалось создать пользователя для теста. Код: {response.status_code}")
    
    response_data = response.json()
    access_token = response_data.get("accessToken")
    refresh_token = response_data.get("refreshToken")
    
    yield user_data, access_token, refresh_token
    
    # Удаляем пользователя после теста
    if access_token:
        with allure.step(f"Удаление тестового пользователя: {user_data['email']}"):
            try:
                UserAPI.delete_user(access_token)
            except:
                pass  # Игнорируем ошибки при удалении


@pytest.fixture
def user_credentials():
    """
    Фикстура для создания пользователя и возврата только credentials для логина
    
    :return: tuple (user_data, access_token для cleanup)
    """
    user_data = generate_user_data()
    
    # Создаем пользователя
    response = UserAPI.create_user(user_data)
    
    if response.status_code != 200:
        pytest.fail(f"Не удалось создать пользователя для теста. Код: {response.status_code}")
    
    response_data = response.json()
    access_token = response_data.get("accessToken")
    
    yield user_data, access_token
    
    # Удаляем пользователя после теста
    if access_token:
        with allure.step(f"Удаление тестового пользователя: {user_data['email']}"):
            try:
                UserAPI.delete_user(access_token)
            except:
                pass  # Игнорируем ошибки при удалении


@pytest.fixture(scope="session")
def ingredients():
    """
    Фикстура для получения списка ингредиентов (один раз на всю сессию)
    
    :return: список ID ингредиентов
    """
    response = OrderAPI.get_ingredients()
    
    if response.status_code != 200:
        pytest.fail(f"Не удалось получить список ингредиентов. Код: {response.status_code}")
    
    ingredients_data = response.json().get("data", [])
    ingredient_ids = [ingredient["_id"] for ingredient in ingredients_data]
    
    return ingredient_ids


@pytest.fixture
def authorized_user_with_order(created_user, ingredients):
    """
    Готовит пользователя, у которого гарантирован хотя бы один заказ.
    Нужен для атомарных тестов получения заказов.
    """
    _, access_token, _ = created_user
    selected_ingredients = ingredients[:2] or ingredients
    order_data = generate_order_data(selected_ingredients)

    create_response = OrderAPI.create_order(order_data, access_token)
    if create_response.status_code != 200:
        pytest.fail(f"Не удалось создать заказ. Код: {create_response.status_code}")

    return access_token
