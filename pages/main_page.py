import allure

import urls
from locators.main_page_locators import MainPageLocators as L
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open_main_page(self):
        self.open(urls.MAIN_PAGE)
        self.find(L.CONSTRUCTOR_TITLE)

    @allure.step('Дождаться авторизации')
    def wait_for_authorization(self):
        self.find(L.ORDER_BUTTON)

    @allure.step('Кликнуть «Конструктор»')
    def click_constructor(self):
        self.click(L.CONSTRUCTOR_LINK)

    @allure.step('Кликнуть «Лента заказов»')
    def click_feed(self):
        self.click(L.FEED_LINK)

    def is_constructor_opened(self):
        return self.is_visible(L.CONSTRUCTOR_TITLE)

    @allure.step('Кликнуть на ингредиент')
    def click_ingredient(self):
        self.click(L.BUN)

    def is_ingredient_modal_visible(self):
        return self.is_visible(L.INGREDIENT_MODAL_TITLE)

    @allure.step('Закрыть всплывающее окно крестиком')
    def close_modal(self):
        self.click(L.MODAL_CLOSE_BUTTON)

    def is_modal_closed(self):
        return self.is_invisible(L.OPENED_MODAL)

    def get_bun_counter(self):
        return int(self.get_text(L.BUN_COUNTER))

    @allure.step('Добавить булку в заказ')
    def add_bun(self):
        self.drag_and_drop(L.BUN, L.BASKET)

    @allure.step('Добавить соус в заказ')
    def add_sauce(self):
        self.drag_and_drop(L.SAUCE, L.BASKET)

    @allure.step('Оформить заказ и получить его номер')
    def create_order(self):
        self.add_bun()
        self.add_sauce()
        self.click(L.ORDER_BUTTON)

        # пока заказ создаётся, в окне показывается заглушка 9999
        def real_number(driver):
            text = driver.find_element(*L.ORDER_NUMBER).text
            return int(text) if text.isdigit() and text != '9999' else False

        number = self.wait(real_number)
        self.close_modal()
        return number
    