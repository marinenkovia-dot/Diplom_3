import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators

class OrderFeedPage(BasePage):

    @allure.step('Проверяем отобразилась ли страница Лента заказов')
    def check_order_feed_header(self):
        return self.element_dispalyed(OrderFeedLocators.ORDER_FEED_HEADER)

    @allure.step('Получаем колличество выполненных заказов за всё время')
    def get_total_counter(self):
        return int(self.get_text(OrderFeedLocators.TOTAL_COUNTER))

    @allure.step('Получаем колличество выполненых заказов за сегодня')
    def get_today_counter(self):
        return int(self.get_text(OrderFeedLocators.TODAY_COUNTER))

    @allure.step('Прооверяем заказ в статусе В работе')
    def order_number_in_progress(self, order_number):
        order_elements = self.find_elements(OrderFeedLocators.IN_PROGRESS_ORDER)
        for element in order_elements:
            if order_number in element.text:
                return True
        return False