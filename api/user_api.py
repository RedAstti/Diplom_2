"""API клиент для работы с пользователями"""

import requests
import allure
from urls import USER_REGISTER, USER_LOGIN, USER_LOGOUT, USER_INFO, USER_DELETE


class UserAPI:
    """Класс для работы с API пользователей"""

    @staticmethod
    @allure.step("Создать пользователя")
    def create_user(payload):
        """
        Регистрация нового пользователя
        
        :param payload: данные пользователя (email, password, name)
        :return: response object
        """
        return requests.post(USER_REGISTER, json=payload)

    @staticmethod
    @allure.step("Логин пользователя")
    def login_user(payload):
        """
        Авторизация пользователя
        
        :param payload: данные для входа (email, password)
        :return: response object
        """
        return requests.post(USER_LOGIN, json=payload)

    @staticmethod
    @allure.step("Выход из системы")
    def logout_user(refresh_token):
        """
        Выход пользователя из системы
        
        :param refresh_token: токен обновления
        :return: response object
        """
        payload = {"token": refresh_token}
        return requests.post(USER_LOGOUT, json=payload)

    @staticmethod
    @allure.step("Получить данные пользователя")
    def get_user_info(access_token):
        """
        Получение информации о пользователе
        
        :param access_token: токен доступа
        :return: response object
        """
        headers = {"Authorization": access_token}
        return requests.get(USER_INFO, headers=headers)

    @staticmethod
    @allure.step("Удалить пользователя")
    def delete_user(access_token):
        """
        Удаление пользователя
        
        :param access_token: токен доступа
        :return: response object
        """
        headers = {"Authorization": access_token}
        return requests.delete(USER_DELETE, headers=headers)
