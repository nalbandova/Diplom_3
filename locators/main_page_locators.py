from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    FEED_LINK = (By.XPATH, "//p[contains(text(), 'Лента')]")
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")

    BUN = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    BUN_COUNTER = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]"
                             "//p[contains(@class, 'counter_counter__num')]")
    SAUCE = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')]"
                       "[.//p[contains(text(), 'Соус')]]")
    BASKET = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list')]")

    OPENED_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    INGREDIENT_MODAL_TITLE = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]"
                                        "//h2[text()='Детали ингредиента']")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]"
                                    "//button[contains(@class, 'close')]")

    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]"
                              "//h2[contains(@class, 'text_type_digits-large')]")
    