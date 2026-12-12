import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC

from data.user_data import USERS
from data.order_data import RENT_DATE, RENT_PERIOD, SCOOTER_COLOR_ID, COMMENT
from pages.page_button_order import MainPage
from pages.page_order import OrderPage
from locators import OrderPageLocators


class TestOrderFlow:

    @allure.title("Позитивный флоу заказа: вход через кнопку «Заказать» сверху, пользователь {name} {surname}")
    @pytest.mark.parametrize(
        "name, surname, address, metro, phone",
        USERS,
        ids=["Анна Петрова", "Дмитрий Соколов"],
    )
    def test_order_created_full_flow_top_button(self, driver, wait, name, surname, address, metro, phone):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        # Точка входа: кнопка «Заказать» сверху
        main_page.open()
        main_page.click_order_button_top(wait)

        # Шаг 1: «Для кого самокат»
        order_page.fill_name(name)
        order_page.fill_surname(surname)
        order_page.fill_address(address)
        order_page.select_metro(metro, wait)
        order_page.fill_phone(phone)
        order_page.click_next_button(wait)

        # Шаг 2: «Про аренду»
        order_page.fill_rent_date(RENT_DATE, wait)
        order_page.select_rent_period(RENT_PERIOD, wait)
        order_page.select_color(SCOOTER_COLOR_ID, wait)
        order_page.fill_comment(COMMENT)
        order_page.click_order_button(wait)
        order_page.confirm_order(wait)

        # Проверка 1: всплывающее окно об успешном создании заказа
        assert order_page.is_success_window_displayed(wait), (
            f"После оформления заказа ({name} {surname}, вход через кнопку «Заказать» сверху) "
            f"не появилось окно «Заказ оформлен»"
        )
   

    @allure.step("Проверка перехода на главную страницу при нажатии логотипа «Самоката»")
    def test_click_samokat_logo(self, driver, wait):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.open()
        main_page.click_order_button_top(wait)   # уходим на страницу заказа
        order_page.click_next_button(wait)       # оказываемся внутри флоу заказа
        
        main_page.click_samokat_logo(wait)
        assert wait.until(EC.url_to_be(MainPage.URL)), ("Клик по логотипу «Самоката» не вернул на главную страницу")

    @allure.step("Проверка перехода на Дзен в новом окне при нажатии логотипа Яндекса") 
    def test_click_yandex_logo(self, driver, wait):
        main_page = MainPage(driver)
        main_page.open()
        original_window = driver.current_window_handle
        main_page.click_yandex_logo(wait)

        wait.until(lambda d: len(d.window_handles) > 1)
        new_window = next(w for w in driver.window_handles if w != original_window)
        driver.switch_to.window(new_window)

        assert wait.until(EC.url_contains("dzen")), (
            "После клика по логотипу Яндекса в новом окне не открылась страница Дзена"
        )

        @allure.title("Вход в окно ввода персональных данных через кнопку «Заказать» посередине страницы")
        def test_order_created_mid_button(self, driver, wait):
            main_page = MainPage(driver)
            main_page.open()
            main_page.click_order_button_middle(wait)   # уходим на страницу заказа
                       
            element = wait.until(EC.visibility_of_element_located(OrderPageLocators.HEAD_FORM))
            assert 'Для кого самокат' in element.text, f"Не найден текст 'Для кого самокат'"