from selenium.webdriver.common.by import By

class MainPageLocators:
    BTN_PERSONAL_CABINET = By.XPATH, "//p[text()='Личный Кабинет']"
    BTN_CONSTRUCTOR = By.XPATH, "//p[text()='Конструктор']"
    CONTAINER_CONSTRUCTOR = By.CSS_SELECTOR, "[class*='ingredients__menuContainer']"