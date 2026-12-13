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

    def __init__(self, driver, wait):
        super().__init__(driver, wait)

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
        # 1. Находим поле и убеждаемся, что оно готово к взаимодействию
        input_field = self.find_visible_element(OrderPageLocators.STATION_INPUT)
        
        # Очищаем поле (на случай, если там уже есть текст)
        input_field.clear()
        input_field.send_keys(metro_text)

        # 2. ВАЖНО: ждём, пока реально появится список подсказок
        # Это тот самый шаг, который делал старый метод стабильным
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.METRO_SUGGESTIONS_LIST))

        # 3. Выбираем первую подсказку стрелкой вниз + Enter
        input_field.send_keys(Keys.ARROW_DOWN)
        input_field.send_keys(Keys.ENTER)

        # 4. Ждём, пока список подсказок исчезнет — это и есть «закрытие дропдауна»
        # Вместо time.sleep используем нормальное условие: списка больше не видно
        self.wait.until(EC.invisibility_of_element_located(OrderPageLocators.METRO_SUGGESTIONS_LIST))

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
        date_input = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_DATE_INPUT))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", date_input)
        date_input.clear()
        date_input.send_keys(date_str)

        # Закрываем календарь
        date_input.send_keys(Keys.ESCAPE)

        # Ждём, что календарь РЕАЛЬНО исчез со страницы
        self.wait.until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".react-datepicker")),
            message="Календарь не закрылся после Escape"
        )

    @allure.step("Выбрать срок аренды")
    def select_rent_period(self, period: str):
        dropdown = self.wait.until(
        EC.element_to_be_clickable(OrderPageLocators.RENT_PERIOD_FIELD),
        message="Контрол срока аренды не стал кликабельным"
        )

        # Диагностика: снимок страницы ПЕРЕД кликом
        Path("debug").mkdir(exist_ok=True)
        self.driver.save_screenshot("debug/BEFORE_CLICK_RENT_PERIOD.png")

        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
        dropdown.click()  # нативный клик: React-обработчики срабатывают предсказуемо

        # Ждём, что дропдаун открылся
        self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".Dropdown-root.is-open")),
            message="Список срока аренды не открылся (нет класса is-open). Смотри debug/BEFORE_CLICK_RENT_PERIOD.png"
        )

        option_locator = (
            OrderPageLocators.RENT_PERIOD_OPTION[0],
            OrderPageLocators.RENT_PERIOD_OPTION[1].format(period=period),
        )
        option = self.wait.until(
            EC.element_to_be_clickable(option_locator),
            message=f"Опция '{period}' не найдена или не кликабельна"
        )
        option.click()

    @allure.step("Выбрать цвет самоката")
    def select_color(self, color_id: str):
        color_label_locator = (
            OrderPageLocators.COLOR_LABEL_BY_ID[0],
            OrderPageLocators.COLOR_LABEL_BY_ID[1].format(color_id=color_id)
        )
        label = self.wait.until(EC.element_to_be_clickable(color_label_locator))
        label.click()


    @allure.step("Ввести комментарий для курьера")
    def fill_comment(self, comment: str):
        input_field = self.find_element(OrderPageLocators.COMMENT_INPUT)
        input_field.send_keys(comment)


    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON_IN_CONTAINER)


    @allure.step("Подтвердить заказ кнопкой «Да»")
    def confirm_order(self):
        confirm_btn = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_YES_BUTTON))
        confirm_btn.click()

    @allure.step("Проверить, что окно «Заказ оформлен» отображено")
    def is_success_window_displayed(self) -> bool:
        try:
            self.find_visible_element(OrderPageLocators.SUCCESS_WINDOW)
            return True
        except TimeoutException:
            return False