from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators
from urls import URL_MAIN


class MainPage:
    URL = URL_MAIN

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def click_order_button(self, entry_point, wait):
        """Кликает по кнопке «Заказать» в точке входа top или bottom."""
        if entry_point == "top":
            locator = MainPageLocators.ORDER_BUTTON_TOP
        else:
            locator = MainPageLocators.ORDER_BUTTON_BOTTOM
        button = wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", button
        )
        button.click()

    def click_samokat_logo(self, wait):
        logo = wait.until(EC.element_to_be_clickable(MainPageLocators.SAMOKAT_LOGO))
        logo.click()

    def click_yandex_logo(self, wait):
        logo = wait.until(EC.element_to_be_clickable(MainPageLocators.YANDEX_LOGO))
        logo.click()