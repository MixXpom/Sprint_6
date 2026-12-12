import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from urls import URL_MAIN
from locators import FaqPageLocators


# Класс главной страницы и раздела «Вопросы о важном»
class ImportantQuestionPage:

    URL = URL_MAIN

    @allure.step("Инициализация ImportantQuestionPage")
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.URL)

    @allure.step("Ожидаем появления раздела «Вопросы о важном».")
    def wait_for_faq(self, wait):
        wait.until(EC.visibility_of_element_located(FaqPageLocators.FAQ_HEADING))

    @allure.step("Скроллит страницу так, чтобы элемент оказался по центру окна.")
    def scroll_to_element(self, block_question):
        element = self.driver.find_element(*block_question)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        return element
    
    @allure.step("Скроллит до элемента и проверяет, что он отображается.") 
    def is_element_visible_in_viewport(self, block_question, wait):
        self.scroll_to_element(block_question)
        return wait.until(EC.visibility_of_element_located(block_question)).is_displayed()

    @allure.step("Кликает по стрелочке вопроса с порядковым номером index (0–7).")
    def click_question(self, index, wait):
        self.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        locator = (
            FaqPageLocators.BUTTON_QUESTION[0],
            FaqPageLocators.BUTTON_QUESTION[1].format(index=index),
        )
        button = wait.until(EC.element_to_be_clickable(locator))
        button.click()

    @allure.step("Возвращает текст ответа вопроса с номером «{index}» после раскрытия.")
    def get_answer_text(self, index, wait):
        locator = (
            FaqPageLocators.TEXT_ANSWER[0],
            FaqPageLocators.TEXT_ANSWER[1].format(index=index),
        )
        panel = wait.until(EC.visibility_of_element_located(locator))
        return panel.text