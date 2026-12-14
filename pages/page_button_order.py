import allure
from pages.base_page import BasePage
from locators.locators import MainPageLocators
from urls import URL_MAIN


class MainPage(BasePage):
    URL = URL_MAIN
    def __init__(self, driver, wait):
        super().__init__(driver, wait) 

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.URL)

    @allure.step("Клик по кнопке «Заказать» в шапке (верх страницы)")
    def click_order_button_top(self):
        locator = MainPageLocators.BLOCK_HEADER_ORDER
        self.click_element(locator)  # * распаковывает кортеж (By, value)

    @allure.step("Клик по кнопке «Заказать» в середине страницы")
    def click_order_button_middle(self):
        # В твоих локаторах нет отдельного локатора для средней кнопки — если он нужен, добавь в locators.py.
        # Сейчас используем тот же, если это одна и та же кнопка, или можно сделать отдельный.
        # Для примера пока оставим тот же — но лучше добавить отдельный локатор в locators.py, например:
        # BUTTON_ORDER_MIDDLE = (By.XPATH, "...")
        # Здесь я оставлю как есть, но в реальном проекте лучше разделить.
        locator = MainPageLocators.BLOCK_HEADER_ORDER  # <-- замени на отдельный, если есть
        self.click_element(locator)

    @allure.step("Клик по логотипу «Самокат»")
    def click_samokat_logo(self):
        locator = MainPageLocators.BUTTON_CAMOKAT
        self.click_element(locator)

    @allure.step("Клик по логотипу Яндекса")
    def click_yandex_logo(self):
        locator = MainPageLocators.BUTTON_YANDEX
        self.click_element(locator)