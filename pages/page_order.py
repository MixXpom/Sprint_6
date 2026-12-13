import allure
import time
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

import os
from pathlib import Path
from pages.base_page import BasePage
from locators.locators import OrderPageLocators


class OrderPage(BasePage):

    @allure.step("Ввести имя")
    def fill_name(self, name: str):
        self.find_element(OrderPageLocators.NAME_INPUT).send_keys(name)

    @allure.step("Ввести фамилию")
    def fill_surname(self, surname: str):
        self.find_element(OrderPageLocators.SURNAME_INPUT).send_keys(surname)

    @allure.step("Ввести адрес")
    def fill_address(self, address: str):
        self.find_element(OrderPageLocators.ADDRESS_INPUT).send_keys(address)

    @allure.step("Выбрать станцию метро")
    def select_metro(self, metro_text: str):
        input_field = self.find_visible_element(OrderPageLocators.STATION_INPUT)
        input_field.click()
        input_field.send_keys(metro_text)
        input_field.send_keys(Keys.ARROW_DOWN)
        input_field.send_keys(Keys.ENTER)
        # 5. Клик по тому же полю — гарантированно убирает список подсказок
        # Это работает даже если Escape не срабатывает
        input_field.click()

    @allure.step("Ввести телефон")
    def fill_phone(self, phone: str):
        debug_dir = Path("debug")
        debug_dir.mkdir(exist_ok=True)
        self.driver.save_screenshot(str(debug_dir / "before_phone.png"))
        phone_input = self.find_visible_element(OrderPageLocators.PHONE_INPUT)
        phone_input.send_keys(phone)

    @allure.step("Нажать кнопку «Далее»")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить дату аренды")
    def fill_rent_date(self, date_str: str):
        date_input = self.find_element(OrderPageLocators.RENT_DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date_str)

    @allure.step("Выбрать срок аренды")
    def select_rent_period(self, period_text: str, wait):
        dropdown = self.find_element(OrderPageLocators.RENT_PERIOD_FIELD)
        dropdown.click()
        option_locator = (OrderPageLocators.RENT_PERIOD_OPTION[0], OrderPageLocators.RENT_PERIOD_OPTION[1].format(period=period_text))
        option = wait.until(EC.element_to_be_clickable(option_locator))
        option.click()

    @allure.step("Выбрать цвет самоката")
    def select_color(self, color_id: str, wait):
        color_label_locator = (OrderPageLocators.COLOR_LABEL_BY_ID[0], OrderPageLocators.COLOR_LABEL_BY_ID[1].format(color_id=color_id))
        label = wait.until(EC.element_to_be_clickable(color_label_locator))
        label.click()

    @allure.step("Ввести комментарий для курьера")
    def fill_comment(self, comment: str):
        self.find_element(OrderPageLocators.COMMENT_INPUT).send_keys(comment)

    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self, wait):
        self.click_element(OrderPageLocators.ORDER_BUTTON_IN_CONTAINER)

    @allure.step("Подтвердить заказ кнопкой «Да»")
    def confirm_order(self, wait):
        confirm_btn = wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_YES_BUTTON))
        confirm_btn.click()

    @allure.step("Проверить, что окно «Заказ оформлен» отображено")
    def is_success_window_displayed(self, wait) -> bool:
        try:
            self.find_visible_element(OrderPageLocators.SUCCESS_WINDOW)
            return True
        except TimeoutException:
            return False