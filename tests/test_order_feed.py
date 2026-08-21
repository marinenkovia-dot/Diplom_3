import allure
from pages.order_feed_page import OrderFeedPage

@allure.feature('Лента заказов')
class TestOrderFeed:

    @allure.title('Увеличение счётчика «Выполнено за всё время» при создании заказа')
    @allure.description('После оформления заказа счётчик выполненных заказов за всё время увеличивается')
    def test_total_counter_increment(self, driver, login):
        main_page = login
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed_button()
        total_before = order_feed_page.get_total_counter()

        main_page.click_constructor_button()
        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        main_page.get_order_number_from_window()
        main_page.close_order_window()

        main_page.click_order_feed_button()
        total_after = order_feed_page.get_total_counter()
        assert total_after == total_before + 1

    @allure.title('Увеличение счётчика «Выполнено за сегодня» при создании заказа')
    @allure.description('После оформления заказа счётчик выполненных заказов за сегодня увеличивается')
    def test_today_counter_increment(self, driver, login):
        main_page = login
        order_feed_page = OrderFeedPage(driver)

        main_page.click_order_feed_button()
        today_before = order_feed_page.get_today_counter()

        main_page.click_constructor_button()
        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        main_page.get_order_number_from_window()
        main_page.close_order_window()

        main_page.click_order_feed_button()
        today_after = order_feed_page.get_today_counter()
        assert today_after == today_before + 1

    @allure.title('Появление номера заказа в разделе «В работе»')
    @allure.description('Номер только что созданного заказа отображается в списке «В работе»')
    def test_order_number_in_progress(self, driver, login):
        main_page = login
        order_feed_page = OrderFeedPage(driver)

        main_page.add_ingredient_to_order()
        main_page.click_order_button()
        order_number = main_page.get_order_number_from_window()
        main_page.close_order_window()

        main_page.click_order_feed_button()
        assert order_feed_page.order_number_in_progress(order_number), order_number