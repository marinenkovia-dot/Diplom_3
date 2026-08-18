import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import data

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
