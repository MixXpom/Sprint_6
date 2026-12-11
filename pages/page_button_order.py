import allure
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators
from urls import URL_MAIN


class MainPage:
    URL = URL_MAIN

    @allure.step("Инициализация MainPage")
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.URL)

    @allure.step("Клик по кнопке «Заказать» в точке входа {entry_point}")
    def click_order_button(self, entry_point, wait):
        if entry_point == "top":
            locator = MainPageLocators.BLOCK_HEADER_ORDER
        else:
            locator = MainPageLocators.BUTTON_ORDER

        button = wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", button
        )
        button.click()

    @allure.step("Клик по логотипу «Самокат»")
    def click_samokat_logo(self, wait):
        logo = wait.until(EC.element_to_be_clickable(MainPageLocators.SAMOKAT_LOGO))
        logo.click()

    @allure.step("Клик по логотипу Яндекса")
    def click_yandex_logo(self, wait):
        logo = wait.until(EC.element_to_be_clickable(MainPageLocators.YANDEX_LOGO))
        logo.click()