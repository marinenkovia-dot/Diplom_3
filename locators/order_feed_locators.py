from selenium.webdriver.common.by import By

class OrderFeedLocators:
    # Заголовок Лента заказов
    ORDER_FEED_HEADER = By.XPATH, "//h1[text()='Лента заказов']"
    # Выполнено заказов за всё время
    TOTAL_COUNTER = By.XPATH, "//p[text()='Выполнено за все время:']/parent::div//p[contains(@class, 'text_type_digits-large')]"
    # Выполнено за сегодня
    TODAY_COUNTER = By.XPATH, "//p[text()='Выполнено за сегодня:']/parent::div//p[contains(@class, 'text_type_digits-large')]"
    # Статус В рабjте
    IN_PROGRESS_ORDER = By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li[contains(@class, 'text_type_digits-default')]"