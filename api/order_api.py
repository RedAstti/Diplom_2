"""API клиент для работы с заказами"""

import requests
import allure
from urls import ORDER_CREATE, ORDER_LIST, ORDER_LIST_ALL, INGREDIENTS_GET


class OrderAPI:
    """Класс для работы с API заказов"""

    @staticmethod
    @allure.step("Создать заказ")
    def create_order(payload, access_token=None):
        """
        Создание нового заказа
        
        :param payload: данные заказа (ingredients - список ID ингредиентов)
        :param access_token: токен доступа (опционально)
        :return: response object
        """
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        
        return requests.post(ORDER_CREATE, json=payload, headers=headers if headers else None)

    @staticmethod
    @allure.step("Получить список заказов пользователя")
    def get_user_orders(access_token):
        """
        Получение списка заказов пользователя
        
        :param access_token: токен доступа
        :return: response object
        """
        headers = {"Authorization": access_token}
        return requests.get(ORDER_LIST, headers=headers)

    @staticmethod
    @allure.step("Получить список всех заказов")
    def get_all_orders():
        """
        Получение списка всех заказов
        
        :return: response object
        """
        return requests.get(ORDER_LIST_ALL)

    @staticmethod
    @allure.step("Получить список ингредиентов")
    def get_ingredients():
        """
        Получение списка всех доступных ингредиентов
        
        :return: response object
        """
        return requests.get(INGREDIENTS_GET)
