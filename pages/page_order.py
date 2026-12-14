import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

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
        # Находим поле и убеждаемся, что оно готово к взаимодействию
        input_field = self.find_visible_element(OrderPageLocators.STATION_INPUT)
        
        # Очищаем поле (на случай, если там уже есть текст)
        input_field.clear()
        input_field.send_keys(metro_text)

        #Ждём, пока реально появится список подсказок
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.METRO_SUGGESTIONS_LIST))

        # Выбираем первую подсказку стрелкой вниз + Enter
        input_field.send_keys(Keys.ARROW_DOWN)
        input_field.send_keys(Keys.ENTER)

        #Ждём, пока список подсказок исчезнет
        self.wait_for_invisibility(OrderPageLocators.METRO_SUGGESTIONS_LIST, message="Список подсказок метро не исчез после выбора станции")

    @allure.step("Ввести телефон")
    def fill_phone(self, phone: str):
        phone_input = self.find_visible_element(OrderPageLocators.PHONE_INPUT)
        phone_input.send_keys(phone)

    @allure.step("Нажать кнопку «Далее»")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить дату аренды")
    def fill_rent_date(self, date_str: str):
        date_input = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_DATE_INPUT))
        self.scroll_to_element_js(OrderPageLocators.RENT_DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date_str)

        # Закрываем календарь
        date_input.send_keys(Keys.ESCAPE)

        # Ждём, что календарь исчез со страницы
        self.wait_for_invisibility(OrderPageLocators.CALENDAR_POPUP, message="Календарь не закрылся после Escape")

    @allure.step("Выбрать срок аренды")
    def select_rent_period(self, period: str):
        self.scroll_to_element_js(OrderPageLocators.RENT_PERIOD_FIELD)
        self.click_element(OrderPageLocators.RENT_PERIOD_FIELD)  

        # Ждём, что дропдаун открылся
        self.wait_for_visibility(OrderPageLocators.RENT_PERIOD_OPEN_LIST, message="Список срока аренды не открылся (нет класса is-open)")

        option_locator = (
            OrderPageLocators.RENT_PERIOD_OPTION[0],
            OrderPageLocators.RENT_PERIOD_OPTION[1].format(period=period),
        )
        self.click_element(option_locator)

    @allure.step("Выбрать цвет самоката")
    def select_color(self, color_id: str):
        color_label_locator = (
            OrderPageLocators.COLOR_LABEL_BY_ID[0],
            OrderPageLocators.COLOR_LABEL_BY_ID[1].format(color_id=color_id)
        )
        self.click_element(color_label_locator)

    @allure.step("Ввести комментарий для курьера")
    def fill_comment(self, comment: str):
        input_field = self.find_element(OrderPageLocators.COMMENT_INPUT)
        input_field.send_keys(comment)


    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON_IN_CONTAINER)


    @allure.step("Подтвердить заказ кнопкой «Да»")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step("Проверить, что окно «Заказ оформлен» отображено")
    def is_success_window_displayed(self) -> bool:
        try:
            self.find_visible_element(OrderPageLocators.SUCCESS_WINDOW)
            return True
        except TimeoutException:
            return False