import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC

from data.user_data import USER_DATA_SET_1, USER_DATA_SET_2
from data.order_data import RENT_DATE, RENT_PERIOD, SCOOTER_COLOR, COMMENT
from pages.page_button_order import MainPage
from pages.page_order import OrderPage


ENTRY_POINTS = ["top", "bottom"]


class TestOrderFlow:

    @allure.title("Позитивный флоу заказа: вход через кнопку «Заказать» ({entry_point}), пользователь {name} {surname}")
    @pytest.mark.parametrize("entry_point", ENTRY_POINTS, ids=["верхняя кнопка", "нижняя кнопка"])
    @pytest.mark.parametrize(
        "name, surname, address, metro, phone",
        [USER_DATA_SET_1, USER_DATA_SET_2],
        ids=["Анна Петрова", "Дмитрий Соколов"],
    )
    def test_order_created_full_flow(self, driver, wait, entry_point, name, surname, address, metro, phone):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        # Точка входа: кнопка «Заказать» сверху или снизу главной
        main_page.open()
        main_page.click_order_button(entry_point, wait)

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
        order_page.select_color(SCOOTER_COLOR, wait)
        order_page.fill_comment(COMMENT)
        order_page.click_order_button(wait)
        order_page.confirm_order(wait)

        # Проверка 1: всплывающее окно об успешном создании заказа
        assert order_page.is_success_window_displayed(wait), (
            f"После оформления заказа ({name} {surname}, вход через кнопку «{entry_point}») "
            f"не появилось окно «Заказ оформлен»"
        )

        # Проверка 2: логотип «Самоката» ведёт на главную страницу
        order_page.click_samokat_logo_via(main_page, wait)
        wait.until(EC.url_to_be(MainPage.URL)), (
            "Клик по логотипу «Самоката» не вернул на главную страницу"
        )

        # Проверка 3: логотип Яндекса открывает Дзен в новом окне
        original_window = driver.current_window_handle
        main_page.click_yandex_logo(wait)
        new_window = [w for w in driver.window_handles if w != original_window][0]
        driver.switch_to.window(new_window)
        wait.until(EC.url_contains("dzen")), (
            "После клика по логотипу Яндекса в новом окне не открылась главная Дзена"
        )
        