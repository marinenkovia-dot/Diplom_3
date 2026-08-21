import allure
import time
from selenium.webdriver.support import expected_conditions as EC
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
        self.click_by_js(MainPageLocators.ORDER_FEED_BUTTON)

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

    @allure.step('Перетаскиваем ингредиент в корзину')
    def add_ingredient_to_order(self):
        source_element = self.find_element(MainPageLocators.INGREDIENT_BUTTON)
        target_element = self.find_element(MainPageLocators.BASKET_AREA)

        script = """
        var source = arguments[0];
        var target = arguments[1];
        
        var sourceRect = source.getBoundingClientRect();
        var targetRect = target.getBoundingClientRect();
        
        var clientX = sourceRect.left + sourceRect.width / 2;
        var clientY = sourceRect.top + sourceRect.height / 2;
        
        // Создаём DataTransfer
        var dt = new DataTransfer();
        
        // dragstart на источнике
        var dragStartEvent = new DragEvent('dragstart', {
            bubbles: true, cancelable: true,
            clientX: clientX, clientY: clientY,
            dataTransfer: dt
        });
        source.dispatchEvent(dragStartEvent);
        
        // dragover на цели (нужен, чтобы drop не был отменён)
        var targetClientX = targetRect.left + targetRect.width / 2;
        var targetClientY = targetRect.top + targetRect.height / 2;
        
        var dragOverEvent = new DragEvent('dragover', {
            bubbles: true, cancelable: true,
            clientX: targetClientX, clientY: targetClientY,
            dataTransfer: dt
        });
        target.dispatchEvent(dragOverEvent);
        
        // drop на цели
        var dropEvent = new DragEvent('drop', {
            bubbles: true, cancelable: true,
            clientX: targetClientX, clientY: targetClientY,
            dataTransfer: dt
        });
        target.dispatchEvent(dropEvent);
        
        // dragend на источнике
        var dragEndEvent = new DragEvent('dragend', {
            bubbles: true, cancelable: true,
            clientX: targetClientX, clientY: targetClientY,
            dataTransfer: dt
        });
        source.dispatchEvent(dragEndEvent);
        """
        self.driver.execute_script(script, source_element, target_element)

    @allure.step('Получаем колличество ингредиента')
    def get_ingredient_counter(self):
        counter_element = self.find_element(MainPageLocators.INGREDIENT_COUNTER)
        return int(counter_element.text) if counter_element.text else 0

    @allure.step('Кликаем Оформить заказ')
    def click_order_button(self):
        self.click_by_js(MainPageLocators.ORDER_BUTTON)

    @allure.step('Получаем номер заказа')
    def get_order_number_from_window(self):
        order_element = self.wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_NUMBER))
        self.wait.until(lambda driver: order_element.text != '9999')
        return order_element.text

    @allure.step('Закрываем окно заказа')
    def close_order_window(self):
        self.click_by_js(MainPageLocators.ORDER_CLOSE_BUTTON)