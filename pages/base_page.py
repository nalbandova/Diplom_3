import allure
from selenium.common.exceptions import (ElementClickInterceptedException,
                                        StaleElementReferenceException)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# В Firefox ActionChains.drag_and_drop не срабатывает на HTML5 drag-and-drop,
# поэтому события перетаскивания отправляются скриптом
DRAG_AND_DROP_SCRIPT = """
const source = arguments[0], target = arguments[1];
const data = new DataTransfer();
const fire = (element, type) => element.dispatchEvent(
    new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer: data}));
fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


class BasePage:
    TIMEOUT = 20

    def __init__(self, driver):
        self.driver = driver

    def wait(self, condition, timeout=TIMEOUT):
        return WebDriverWait(
            self.driver, timeout,
            ignored_exceptions=[StaleElementReferenceException,
                                ElementClickInterceptedException]
        ).until(condition)

    def open(self, url):
        self.driver.get(url)

    def find(self, locator):
        return self.wait(EC.visibility_of_element_located(locator))

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def wait_for(self, check, timeout=TIMEOUT):
        """Повторяет check() до тех пор, пока он не вернёт значение, отличное от False."""
        return self.wait(lambda _: check(), timeout)

    def click(self, locator):
        # повторяем клик, пока элемент перекрыт оверлеем загрузки
        def try_click():
            self.driver.find_element(*locator).click()
            return True
        self.wait_for(try_click)

    def fill(self, locator, value):
        self.find(locator).send_keys(value)

    def get_text(self, locator):
        return self.find(locator).text

    def get_texts(self, locator):
        return [element.text for element in self.find_elements(locator)]

    def is_visible(self, locator):
        return self.find(locator).is_displayed()

    def is_invisible(self, locator):
        return bool(self.wait(EC.invisibility_of_element_located(locator)))

    def drag_and_drop(self, source_locator, target_locator):
        source = self.find(source_locator)
        target = self.find(target_locator)
        self.driver.execute_script(DRAG_AND_DROP_SCRIPT, source, target)

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url
    