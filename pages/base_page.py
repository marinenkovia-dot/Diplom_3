import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import BASE_URL

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(BASE_URL)

    @allure.step('Кликаем на локатор "{locator}"')
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    @allure.step('Ждём пока элемент "{locator}" отобразится')
    def element_dispalyed(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))