import allure

import urls


@allure.feature('Основная функциональность')
class TestMainFunctionality:

    @allure.title('Переход по клику на «Конструктор»')
    def test_click_constructor_opens_constructor(self, main_page):
        main_page.click_feed()
        main_page.click_constructor()
        assert main_page.is_constructor_opened()

    @allure.title('Переход по клику на «Лента заказов»')
    def test_click_feed_opens_feed(self, main_page):
        main_page.click_feed()
        assert main_page.get_current_url() == urls.FEED_PAGE

    @allure.title('Клик на ингредиент открывает окно с деталями')
    def test_click_ingredient_opens_modal(self, main_page):
        main_page.click_ingredient()
        assert main_page.is_ingredient_modal_visible()

    @allure.title('Окно с деталями закрывается крестиком')
    def test_close_button_closes_modal(self, main_page):
        main_page.click_ingredient()
        main_page.close_modal()
        assert main_page.is_modal_closed()

    @allure.title('Счётчик ингредиента увеличивается при добавлении в заказ')
    def test_adding_ingredient_increases_counter(self, main_page):
        before = main_page.get_bun_counter()
        main_page.add_bun()
        assert main_page.get_bun_counter() > before
        