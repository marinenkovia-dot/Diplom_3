from selenium.webdriver.common.by import By

class OrderFeedLocators:
    ORDER_FEED_HEADER = By.XPATH, "//h1[text()='Лента заказов']"

    TOTAL_COUNTER = By.XPATH, "//p[text()='Выполнено за все время:']/parent::div//p[contains(@class, 'text_type_digits-large')]"

    ORDER_NUMBER = By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]"

    CLOSE_BUTTON = By.XPATH, "//button[contains(@class, 'close')]"

    TODAY_COUNTER = By.XPATH, "//p[text()='Выполнено за сегодня:']/parent::div//p[contains(@class, 'text_type_digits-large')]"