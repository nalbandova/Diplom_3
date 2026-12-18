import allure


@allure.feature('Лента заказов')
class TestOrderFeed:

    @allure.title('Новый заказ увеличивает счётчик «Выполнено за всё время»')
    def test_new_order_increases_total_counter(self, authorized_main_page, feed_page):
        feed_page.open_feed_page()
        before = feed_page.get_total_counter()
        authorized_main_page.open_main_page()
        authorized_main_page.create_order()
        feed_page.open_feed_page()
        assert feed_page.wait_total_counter_above(before) > before

    @allure.title('Новый заказ увеличивает счётчик «Выполнено за сегодня»')
    def test_new_order_increases_today_counter(self, authorized_main_page, feed_page):
        feed_page.open_feed_page()
        before = feed_page.get_today_counter()
        authorized_main_page.open_main_page()
        authorized_main_page.create_order()
        feed_page.open_feed_page()
        assert feed_page.wait_today_counter_above(before) > before

    @allure.title('Номер нового заказа появляется в разделе «В работе»')
    def test_new_order_number_appears_in_progress(self, authorized_main_page, feed_page):
        number = authorized_main_page.create_order()
        feed_page.open_feed_page()
        assert feed_page.is_order_in_progress(number)
        