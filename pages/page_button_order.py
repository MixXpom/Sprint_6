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

     #Клик только по верхней кнопке 
    @allure.step("Клик по кнопке «Заказать» в шапке (верх страницы)")
    def click_order_button_top(self, wait):
        locator = MainPageLocators.BLOCK_HEADER_ORDER
        button = wait.until(EC.element_to_be_clickable(locator))
        button.click()

    #Клик только по кнопке в середине страницы
    @allure.step("Клик по кнопке «Заказать» в середине страницы")
    def click_order_button_middle(self, wait):
        locator = MainPageLocators.BUTTON_ORDER
        button = wait.until(EC.element_to_be_clickable(locator))
        
        self._scroll_to_center(button)
        button.click()

    # Вспомогательный метод прокрутки 
    def _scroll_to_center(self, element):
        """Внутренняя утилита для прокрутки элемента в центр экрана."""
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    @allure.step("Клик по логотипу «Самокат»")
    def click_samokat_logo(self, wait):
        logo = wait.until(EC.element_to_be_clickable(MainPageLocators.BUTTON_CAMOKAT))
        logo.click()

    @allure.step("Клик по логотипу Яндекса")
    def click_yandex_logo(self, wait):
        logo = wait.until(EC.element_to_be_clickable(MainPageLocators.BUTTON_YANDEX))
        logo.click()