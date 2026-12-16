import pytest
from selenium import webdriver

import helpers
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        options = webdriver.ChromeOptions()
        options.add_argument('--window-size=1920,1080')
        browser = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        options.add_argument('--width=1920')
        options.add_argument('--height=1080')
        browser = webdriver.Firefox(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open_main_page()
    return page


@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)


@pytest.fixture
def user():
    new_user = helpers.create_user()
    yield new_user
    helpers.delete_user(new_user)


@pytest.fixture
def authorized_main_page(driver, user):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(user['email'], user['password'])
    page = MainPage(driver)
    page.wait_for_authorization()
    return page
