import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import data
from pages.main_page import MainPage
from pages.login_page import LoginPage
from helpers import register_user, delete_user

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

@pytest.fixture
def login(driver):
    user_reg = register_user()
    test_email = user_reg.json()['user']['email']
    token = user_reg.json()['accessToken']

    main_page = MainPage(driver)
    main_page.open()
    main_page.click_personal_cabinet_btn()
    login_page = LoginPage(driver)
    login_page.login(test_email, data.TEST_PASSWORD)
    main_page.check_container_constructor()

    yield main_page
    delete_user(token)
