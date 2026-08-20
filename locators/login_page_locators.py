from selenium.webdriver.common.by import By

class LoginPageLocators:
    INPUT_EMAIL = By.XPATH, "//label[text()='Email']/parent::div//input"
    INPUT_PASSWORD = By.CSS_SELECTOR, "input[name='Пароль']"

    BTN_LOGIN = By.XPATH, "//button[text()='Войти']"