from selenium.webdriver.common.by import By

class MainPageLocators:
    BTN_PERSONAL_CABINET = By.XPATH, "//p[text()='Личный Кабинет']"
    BTN_CONSTRUCTOR = By.XPATH, "//p[text()='Конструктор']"
    CONTAINER_CONSTRUCTOR = By.CSS_SELECTOR, "[class*='ingredients__menuContainer']"
    ORDER_FEED_BUTTON = By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText') and text()='Лента Заказов']"
    INGREDIENT_BUTTON = By.XPATH, "//p[contains(@class, 'BurgerIngredient_ingredient__text') and text()='Флюоресцентная булка R2-D3']"
    INGREDIENT_COUNTER = By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']/ancestor::a[contains(@class, 'BurgerIngredient_ingredient')]//p[contains(@class, 'counter_counter__num')]"
    INGREDIENT_DETAIL_WINDOW = By.XPATH, "//p[contains(@class, 'text text_type_main-medium mb-8') and text()='Флюоресцентная булка R2-D3']"
    BTN_CLOSE_INGREDIENT_DETAIL_WINDOW = By.XPATH, "//button[contains(@class, 'close')]"

    BASKET_AREA = By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]"