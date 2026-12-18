import allure

import urls
from locators.login_page_locators import LoginPageLocators as L
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Открыть страницу входа')
    def open_login_page(self):
        self.open(urls.LOGIN_PAGE)

    @allure.step('Авторизоваться')
    def login(self, email, password):
        self.fill(L.EMAIL_INPUT, email)
        self.fill(L.PASSWORD_INPUT, password)
        self.click(L.LOGIN_BUTTON)
        