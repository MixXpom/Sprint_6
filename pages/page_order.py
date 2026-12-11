import allure
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from locators import OrderPageLocators
from urls import URL_ORDER


class OrderPage:
    URL = URL_ORDER

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу заказов")
    def open(self):
            self.driver.get(self.URL)

    # Шаг 1: «Для кого самокат»

    def fill_name(self, value):
        self.driver.find_element(*OrderPageLocators.NAME_INPUT).send_keys(value)

    def fill_surname(self, value):
        self.driver.find_element(*OrderPageLocators.SURNAME_INPUT).send_keys(value)

    def fill_address(self, value):
        self.driver.find_element(*OrderPageLocators.ADDRESS_INPUT).send_keys(value)
   
    @allure.step("Выбрать станцию метро «{value}» через клавиатуру")
    def select_metro(self, value, wait):
        """Вводит станцию и выбирает первую подсказку клавишами стрелка-вниз + Enter."""
        field = wait.until(EC.element_to_be_clickable(OrderPageLocators.STATION_INPUT))
        field.clear()
        field.send_keys(value)
        # Ждём, что список подсказок действительно открылся
        wait.until(EC.visibility_of_element_located(OrderPageLocators.METRO_SUGGESTIONS_LIST))
        time.sleep(0.3)
        field.send_keys(Keys.ARROW_DOWN)
        field.send_keys(Keys.ENTER)


    def fill_phone(self, value):
            self.driver.find_element(*OrderPageLocators.PHONE_INPUT).send_keys(value)

    def click_next_button(self, wait):
        wait.until(EC.element_to_be_clickable(OrderPageLocators.NEXT_BUTTON)).click()

    # Шаг 2: «Про аренду»

    def fill_rent_date(self, value, wait):
        field = wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_DATE_INPUT))
        field.clear()
        field.send_keys(value)

        # Даём календарю открыться и «усесться» после рендера
        time.sleep(0.3)

        # Закрываем календарь: без этого он перекрывает dropdown «Срок аренды»,
        # и следующий клик падает с element click intercepted
        field.send_keys(Keys.ESCAPE)
        
    def select_rent_period(self, period, wait):
        wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_PERIOD_FIELD)).click()
        option = (
            OrderPageLocators.RENT_PERIOD_OPTION[0],
            OrderPageLocators.RENT_PERIOD_OPTION[1].format(period=period),
        )
        wait.until(EC.element_to_be_clickable(option)).click()

    def select_color(self, color, wait):
        checkbox = (
            OrderPageLocators.COLOR_CHECKBOX[0],
            OrderPageLocators.COLOR_CHECKBOX[1].format(color=color),
        )
        element = wait.until(EC.element_to_be_clickable(checkbox))
        if not element.is_selected():
            element.click()

    def fill_comment(self, value):
        self.driver.find_element(*OrderPageLocators.COMMENT_INPUT).send_keys(value)

    def click_order_button(self, wait):
        wait.until(EC.element_to_be_clickable(OrderPageLocators.ORDER_BUTTON)).click()

    def confirm_order(self, wait):
        wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_YES_BUTTON)).click()

    def is_success_window_displayed(self, wait):
        window = wait.until(
            EC.visibility_of_element_located(OrderPageLocators.SUCCESS_WINDOW)
        )
        return window.is_displayed()