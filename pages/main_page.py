#from selenium.webdriver.common.action_chains import ActionChains
import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    @allure.step('Кликаем на Личный кабинет')
    def click_personal_cabinet_btn(self):
        self.click(MainPageLocators.BTN_PERSONAL_CABINET)

    @allure.step('Кликаем на Конструктор')
    def click_constructor_button(self):
        self.click(MainPageLocators.BTN_CONSTRUCTOR)

    @allure.step('Проверяем отобразился ли Конструктор')
    def check_container_constructor(self):
        return self.element_dispalyed(MainPageLocators.CONTAINER_CONSTRUCTOR)

    @allure.step('Кликаем на Лента заказов')
    def click_order_feed_button(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)