from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from urls import URL_MAIN
from locators import MainPageLocators, FaqPageLocators


# Класс главной страницы и раздела «Вопросы о важном»
class ImportantQuestionPage:

    URL = URL_MAIN

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    # нажимаем на кнопку «Куки»
    def accept_cookies(self, wait):
        """Закрывает баннер куки, если он показан."""
        try:
            wait.until(EC.element_to_be_clickable(MainPageLocators.COOKIE_BUTTON)).click()
        except TimeoutException:
            pass  # баннера нет — ничего не делаем

    # ожидаем появления раздела «Вопросы о важном»
    def wait_for_faq(self, wait):
        wait.until(EC.visibility_of_element_located(MainPageLocators.FAQ_HEADING))

    def scroll_to_element(self, block_question):
        """Скроллит страницу так, чтобы элемент оказался по центру окна."""
        element = self.driver.find_element(*block_question)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        return element

    def is_element_visible_in_viewport(self, block_question, wait):
        """Скроллит до элемента и проверяет, что он отображается."""
        self.scroll_to_element(block_question)
        return wait.until(EC.visibility_of_element_located(block_question)).is_displayed()

    def click_question(self, index, wait):
        """Кликает по стрелочке вопроса с порядковым номером index (0–7)."""
        self.scroll_to_element(MainPageLocators.FAQ_HEADING)
        locator = (
            FaqPageLocators.QUESTION_BUTTON[0],
            FaqPageLocators.QUESTION_BUTTON[1].format(index=index),
        )
        button = wait.until(EC.element_to_be_clickable(locator))
        button.click()

    def get_answer_text(self, index, wait):
        """Возвращает текст ответа вопроса с номером index после раскрытия."""
        locator = (
            FaqPageLocators.ANSWER_PANEL[0],
            FaqPageLocators.ANSWER_PANEL[1].format(index=index),
        )
        panel = wait.until(EC.visibility_of_element_located(locator))
        return panel.text