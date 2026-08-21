import pytest
import requests
import allure
import random
import string
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import data
from pages.main_page import MainPage
from pages.login_page import LoginPage

@pytest.fixture
def driver():

    browser = data.BROWSER

    if browser == 'Chrome':
        options = ChromeOptions()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(5)
        yield driver
        driver.quit()

    if browser == 'Firefox':
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)
        driver.implicitly_wait(5)
        yield driver
        driver.quit()

def _generate_user_data():
    """Генерирует уникальные данные для пользователя"""
    return {
        "email": f"test_{''.join(random.choice(string.ascii_lowercase) for _ in range(8))}@yandex.ru",
        "password": data.TEST_PASSWORD,
        "name": 'Test_Name'}

@staticmethod
@allure.step('Регистрация пользователя по API')
def register():
    url = f"{data.BASE_URL}/api/auth/register"
    payload = _generate_user_data()
    return requests.post(url, json=payload)

@staticmethod
@allure.step('Удаление пользователя по API')
def delete_user(token):
    url = f"{data.BASE_URL}/api/auth/user"
    headers = {"Authorization": token}
    return requests.delete(url, headers=headers)

@pytest.fixture
def login(driver):
    user_reg = register()
    TEST_EMAIL = user_reg.json()['user']['email']
    token = user_reg.json()['accessToken']
    main_page = MainPage(driver)
    main_page.open()
    main_page.click_personal_cabinet_btn()
    login_page = LoginPage(driver)
    login_page.login(TEST_EMAIL, data.TEST_PASSWORD)
    main_page.check_container_constructor()
    yield main_page
    delete_user(token)
