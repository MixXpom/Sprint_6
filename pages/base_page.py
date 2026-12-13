from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from urls import URL_MAIN

class BasePage:
    URL = URL_MAIN

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.URL)

    def find_element(self, locator):
        """locator — кортеж (By, value), как в locators.py"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator, retries=3):
        """Безопасный клик: при ElementClickIntercepted скроллит и повторяет."""
        for attempt in range(retries):
            try:
                element = self.wait.until(EC.element_to_be_clickable(locator))
                element.click()
                return element
            except ElementClickInterceptedException:
                if attempt == retries - 1:
                    raise
                self.scroll_to_center(locator)
        raise TimeoutException(f"Не удалось кликнуть по {locator}")

    def scroll_to_center(self, locator):
        element = self.find_visible_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def is_element_visible_in_viewport(self, locator) -> bool:
        element = self.find_visible_element(locator)
        script = """
        var elem = arguments[0];
        var rect = elem.getBoundingClientRect();
        return (
            rect.top >= 0 && rect.left >= 0 &&
            rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
            rect.right <= (window.innerWidth || document.documentElement.clientWidth)
        );
        """
        return self.driver.execute_script(script, element)

    def get_text(self, locator):
        return self.find_visible_element(locator).text.strip()
