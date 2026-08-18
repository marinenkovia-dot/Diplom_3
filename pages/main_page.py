from selenium.webdriver.common.action_chains import ActionChains
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    def click_personal_cabinet_btn(self):
        self.click(MainPageLocators.BTN_PERSONAL_CABINET)

    def click_constructor_button(self):
        self.click(MainPageLocators.BTN_CONSTRUCTOR)

    def check_container_constructor(self):
        return self.element_dispalyed(MainPageLocators.CONTAINER_CONSTRUCTOR)