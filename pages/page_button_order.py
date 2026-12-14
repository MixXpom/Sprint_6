import allure
from pages.base_page import BasePage
from locators.locators import MainPageLocators
from urls import URL_MAIN


class MainPage(BasePage):
    URL = URL_MAIN
    
    @allure.step("Открыть главную страницу")
    def open(self):
        super().open()

    @allure.step("Клик по кнопке «Заказать» в шапке (верх страницы)")
    def click_order_button_top(self):
        locator = MainPageLocators.BLOCK_HEADER_ORDER
        self.click_element(locator)  

    @allure.step("Клик по кнопке «Заказать» в середине страницы")
    def click_order_button_middle(self):
        locator = MainPageLocators.BLOCK_HEADER_ORDER 
        self.click_element(locator)

    @allure.step("Клик по логотипу «Самокат»")
    def click_samokat_logo(self):
        locator = MainPageLocators.BUTTON_CAMOKAT
        self.click_element(locator)

    @allure.step("Клик по логотипу Яндекса")
    def click_yandex_logo(self):
        locator = MainPageLocators.BUTTON_YANDEX
        self.click_element(locator)