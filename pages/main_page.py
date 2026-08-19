from selenium.webdriver.common.action_chains import ActionChains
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

    @allure.step('Ждём отображения контейнера Конструктор')
    def check_container_constructor(self):
        return self.element_dispalyed(MainPageLocators.CONTAINER_CONSTRUCTOR)

    @allure.step('Кликаем на Лента заказов')
    def click_order_feed_button(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Кликаем по игредиенту')
    def click_ingredient(self):
        self.click(MainPageLocators.INGREDIENT_BUTTON)

    @allure.step('Ждём отображения окна с деталями ингредиента')
    def check_ingredient_detail_window(self):
        return self.element_dispalyed(MainPageLocators.INGREDIENT_DETAIL_WINDOW)

    @allure.step('Кликаем на крестик закрытия окна деталей ингредиента')
    def click_close_ingredient_detail_window(self):
        self.click(MainPageLocators.BTN_CLOSE_INGREDIENT_DETAIL_WINDOW)

    @allure.step('Проверяем что окно деталей ингредиента закрылось')
    def ingredient_detail_window_closed(self):
        return self.element_present(MainPageLocators.INGREDIENT_DETAIL_WINDOW)

    def add_ingredient_to_order(self):
        """Перетаскивание ингредиента в корзину."""

        source_element = self.find_element(MainPageLocators.INGREDIENT_BUTTON)
       
        target_element = self.find_element(MainPageLocators.BASKET_AREA)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source_element, target_element).perform()

    def get_ingredient_counter(self):
        counter_element = self.find_element(MainPageLocators.INGREDIENT_COUNTER)
        return int(counter_element.text) if counter_element.text else 0
  