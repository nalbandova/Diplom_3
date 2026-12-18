from selenium.webdriver.common.by import By


class FeedPageLocators:
    TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    TOTAL_COUNTER = (By.XPATH, "//p[contains(text(), 'Выполнено за вс')]/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p")
    IN_PROGRESS_NUMBERS = (By.XPATH, "//p[contains(text(), 'В работе')]/following-sibling::ul/li")
    