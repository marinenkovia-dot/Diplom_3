import allure
import pytest
import time
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

@allure.feature('Основная функциональность')
class TestMainFunctionality:

    @allure.title('Переход по клику на «Конструктор»')
    @allure.description('Проверяем, что клик по кнопке «Конструктор» открывает главную страницу')
    def test_constructor_navigation(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        # Кликаем на Линый кабинет
        main_page.click_personal_cabinet_btn()
        # Возвращаемся через клик на Конструктор
        main_page.click_constructor_button()
        container_show = main_page.check_container_constructor()
        assert container_show.is_displayed()

    @allure.title('Переход по клику на раздел «Лента заказов»')
    @allure.description('Проверяем, что клик по кнопке «Лента заказов» открывает страницу ленты')
    def test_order_feed_navigation(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_feed_button()
        order_feed_page = OrderFeedPage(driver)
        assert order_feed_page.check_order_feed_header().is_displayed()

    @allure.title('Появление всплывающего окна с деталями ингредиента')
    @allure.description('Клик по ингредиенту открывает окно с деталями')
    def test_ingredient_detail_window_appears(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_ingredient()
        assert main_page.check_ingredient_detail_window().is_displayed()
