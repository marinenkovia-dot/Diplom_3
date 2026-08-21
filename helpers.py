import random
import string
import requests
import allure
import data

def generate_user_data():
    """Генерирует уникальные данные для пользователя"""
    return {
        "email": f"test_{''.join(random.choice(string.ascii_lowercase) for _ in range(8))}@yandex.ru",
        "password": data.TEST_PASSWORD,
        "name": 'Test_Name'
    }

@allure.step('Регистрация пользователя по API')
def register_user():
    """Регистрирует пользователя через API и возвращает ответ"""
    url = f"{data.BASE_URL}/api/auth/register"
    payload = generate_user_data()
    return requests.post(url, json=payload)

@allure.step('Удаление пользователя по API')
def delete_user(token):
    """Удаляет пользователя через API по токену"""
    url = f"{data.BASE_URL}/api/auth/user"
    headers = {"Authorization": token}
    return requests.delete(url, headers=headers)
