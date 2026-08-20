from selenium.webdriver.common.by import By

class MainPageLocators:
    name_ingredient = 'Флюоресцентная булка R2-D3'

    # Кнопка Личный кабинет
    BTN_PERSONAL_CABINET = By.XPATH, "//p[text()='Личный Кабинет']" 
    # Кнопка Лента заказов
    ORDER_FEED_BUTTON = By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText') and text()='Лента Заказов']"
    # Кнопка оформления заказа
    ORDER_BUTTON = By.XPATH, "//button[text()='Оформить заказ']"
    # Номер заказа
    ORDER_NUMBER = By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]"
    # Закрытие окна заказа
    CLOSE_BUTTON = By.XPATH, "//button[contains(@class, 'close')]"
    
    # Кнопка Конструктор
    BTN_CONSTRUCTOR = By.XPATH, "//p[text()='Конструктор']"
    # Контейнер конструктора
    CONTAINER_CONSTRUCTOR = By.CSS_SELECTOR, "[class*='ingredients__menuContainer']"
    # Счётчик ингредиента
    INGREDIENT_COUNTER = By.XPATH, f"//p[text()='{name_ingredient}']/ancestor::a[contains(@class, 'BurgerIngredient_ingredient')]//p[contains(@class, 'counter_counter__num')]"
    # Ингредиент
    INGREDIENT_BUTTON = By.XPATH, f"//p[contains(@class, 'BurgerIngredient_ingredient__text') and text()='{name_ingredient}']"

    # Окно детали ингредиента
    INGREDIENT_DETAIL_WINDOW = By.XPATH, f"//p[contains(@class, 'text text_type_main-medium mb-8') and text()='{name_ingredient}']"
    # Кнопка закрытия окна с деталями ингредиента
    BTN_CLOSE_INGREDIENT_DETAIL_WINDOW = By.XPATH, "//button[contains(@class, 'close')]"  

    # Поле корзины
    BASKET_AREA = By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]"