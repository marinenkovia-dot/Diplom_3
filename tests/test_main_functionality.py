import allure
import pytest
from pages.main_page import MainPage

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