from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import BASE_URL

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(BASE_URL)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def element_dispalyed(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def element_present(self, locator):
        try:
            self.wait.until(EC.invisibility_of_element_located(locator))
            return True
        except:
            return False

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def get_text(self, locator):
        element = self.find_element(locator)
        return element.text

    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click_by_js(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.execute_script("arguments[0].click();", element)

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)