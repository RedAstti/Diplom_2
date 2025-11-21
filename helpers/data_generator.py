"""Генераторы тестовых данных"""

import random
import string


def generate_random_string(length=10):
    """
    Генерирует случайную строку из букв нижнего регистра
    
    :param length: длина строки
    :return: случайная строка
    """
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))


def generate_random_email():
    """
    Генерирует случайный email
    
    :return: случайный email
    """
    return f"{generate_random_string(10)}@test.ru"


def generate_user_data():
    """
    Генерирует данные для создания пользователя
    
    :return: словарь с email, password, name
    """
    return {
        "email": generate_random_email(),
        "password": generate_random_string(10),
        "name": generate_random_string(8)
    }


def generate_order_data(ingredients):
    """
    Генерирует данные для создания заказа
    
    :param ingredients: список ID ингредиентов
    :return: словарь с данными заказа
    """
    return {
        "ingredients": ingredients
    }
