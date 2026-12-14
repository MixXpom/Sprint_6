from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from urls import URL_MAIN
import allure

class BasePage:
    URL = URL_MAIN

    def __init__(self, driver, wait: WebDriverWait):
        self.driver = driver
        self.wait = wait

    @allure.step("Открыть страницу")
    def open(self):
        self.driver.get(self.URL)

    @allure.step("Найти элемент по локатору {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти видимый элемент по локатору {locator}")
    def find_visible_element(self, locator):
                return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Кликнуть по элементу {locator}")
    def click_element(self, locator, retries=3):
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

    @allure.step("Прокрутить элемент {locator} в центр экрана")
    def scroll_to_center(self, locator):
        element = self.find_visible_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step("Проверить, что элемент {locator} виден  на экране")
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
    
    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        return self.find_visible_element(locator).text.strip()

    @allure.step("Скролл к элементу {locator} через JS")
    def scroll_to_element_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        return element

    @allure.step("Дождаться кликабельности элемента {locator}")
    def wait_for_clickable(self, locator, message: str = ""):
        return self.wait.until(EC.element_to_be_clickable(locator), message=message)

    @allure.step("Дождаться исчезновения элемента {locator}")
    def wait_for_invisibility(self, locator, message: str = ""):
        return self.wait.until(EC.invisibility_of_element_located(locator), message=message)
    
    @allure.step("Дождаться видимости элемента {locator}")
    def wait_for_visibility(self, locator, message: str = ""):
        return self.wait.until(EC.visibility_of_element_located(locator), message=message)
