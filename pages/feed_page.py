import allure

import urls
from locators.feed_page_locators import FeedPageLocators as L
from pages.base_page import BasePage


class FeedPage(BasePage):

    @allure.step('Открыть «Ленту заказов»')
    def open_feed_page(self):
        self.open(urls.FEED_PAGE)
        self.find(L.TITLE)

    def is_feed_opened(self):
        return self.is_visible(L.TITLE)

    def _read_counter(self, locator):
        return int(self.get_text(locator).replace(' ', ''))

    @allure.step('Получить счётчик «Выполнено за всё время»')
    def get_total_counter(self):
        return self._read_counter(L.TOTAL_COUNTER)

    @allure.step('Получить счётчик «Выполнено за сегодня»')
    def get_today_counter(self):
        return self._read_counter(L.TODAY_COUNTER)

    def _wait_increase(self, locator, previous):
        def increased(driver):
            value = int(driver.find_element(*locator).text.replace(' ', ''))
            return value if value > previous else False
        return self.wait(increased, timeout=60)

    @allure.step('Дождаться увеличения счётчика «за всё время»')
    def wait_total_counter_above(self, previous):
        return self._wait_increase(L.TOTAL_COUNTER, previous)

    @allure.step('Дождаться увеличения счётчика «за сегодня»')
    def wait_today_counter_above(self, previous):
        return self._wait_increase(L.TODAY_COUNTER, previous)

    @allure.step('Дождаться номера заказа {number} в разделе «В работе»')
    def is_order_in_progress(self, number):
        def in_list(driver):
            items = driver.find_elements(*L.IN_PROGRESS_NUMBERS)
            return any(i.text.isdigit() and int(i.text) == number for i in items)
        return self.wait(in_list, timeout=60)
    