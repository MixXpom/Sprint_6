import allure
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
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
    @allure.step("Вводит значение Имени «{value}»")
    def fill_name(self, value):
        self.driver.find_element(*OrderPageLocators.NAME_INPUT).send_keys(value)
    
    @allure.step("Вводит значение Фамилии «{value}»")
    def fill_surname(self, value):
        self.driver.find_element(*OrderPageLocators.SURNAME_INPUT).send_keys(value)

    @allure.step("Вводит значение Адрес доставки «{value}»")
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

    @allure.step("Вводит значение номера телефона «{value}»")
    def fill_phone(self, value):
            self.driver.find_element(*OrderPageLocators.PHONE_INPUT).send_keys(value)

    @allure.step("Нажимает на кнопку Далее")
    def click_next_button(self, wait):
        wait.until(EC.element_to_be_clickable(OrderPageLocators.NEXT_BUTTON)).click()

    # Шаг 2: «Про аренду»
    @allure.step("Вводит значение даты аренда «{value}»")
    def fill_rent_date(self, value, wait):
        field = wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_DATE_INPUT))
        field.clear()
        field.send_keys(value)

        # Даём календарю открыться и «усесться» после рендера
        time.sleep(0.3)

        # Закрываем календарь: без этого он перекрывает dropdown «Срок аренды»,
        # и следующий клик падает с element click intercepted
        field.send_keys(Keys.ESCAPE)

    @allure.step("Выбирает вариант длительности.")    
    def select_rent_period(self, period, wait):
        wait.until(EC.element_to_be_clickable(OrderPageLocators.RENT_PERIOD_FIELD)).click()
        option = (
            OrderPageLocators.RENT_PERIOD_OPTION[0],
            OrderPageLocators.RENT_PERIOD_OPTION[1].format(period=period),
        )
        wait.until(EC.element_to_be_clickable(option)).click()

    @allure.step("Выбрать цвет самоката: {color_id}")
    def select_color(self, color_id, wait):
        """
        color_id: 'black' или 'grey' — это значение атрибута for у label и id у input.
        """
        # 1. Локатор на видимый label (кликабельная зона)
        label_locator = (
            OrderPageLocators.COLOR_LABEL_BY_ID[0],
            OrderPageLocators.COLOR_LABEL_BY_ID[1].format(color_id=color_id),
        )

        # 2. Ждём и кликаем по label (как делает пользователь)
        try:
            label_element = wait.until(EC.element_to_be_clickable(label_locator))
            label_element.click()
        except TimeoutException:
            raise AssertionError(
                f"Не удалось найти кликабельный label для цвета '{color_id}'. "
                "Проверь, что страница загружена и элемент виден."
            )
        
    @allure.step("Вводит комментраий для курьера")
    def fill_comment(self, value):
        self.driver.find_element(*OrderPageLocators.COMMENT_INPUT).send_keys(value)

    @allure.step("Нажимает на кнопку Заказать")
    def click_order_button(self, wait):
        element = wait.until(EC.element_to_be_clickable(OrderPageLocators.ORDER_BUTTON_IN_CONTAINER))
        element.click()


    @allure.step("Подтвердить заказ кнопкой «Да»")
    def confirm_order(self, wait):
        #Ждём, пока кнопка станет кликабельна (не перекрыта оверлеем)
        button = wait.until(EC.element_to_be_clickable(OrderPageLocators.CONFIRM_YES_BUTTON))
        button.click()
        # Проверяем, что модалка закрылась (позитивная проверка результата)
        wait.until(EC.invisibility_of_element_located(OrderPageLocators.ORDER_SUCCESS_HEADER))

    @allure.step("Проверить, что окно успеха отображено на экране")
    def is_success_window_displayed(self, wait):
        window = wait.until(
            EC.visibility_of_element_located(OrderPageLocators.SUCCESS_WINDOW)
        )
        return window.is_displayed()