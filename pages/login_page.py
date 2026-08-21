from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage

class LoginPage(BasePage):

    def login(self, email, password):
        self.find_element(LoginPageLocators.INPUT_EMAIL).send_keys(email)
        self.find_element(LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        self.click(LoginPageLocators.BTN_LOGIN)

