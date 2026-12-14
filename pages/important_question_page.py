import allure
from pages.base_page import BasePage
from locators.locators import FaqPageLocators

# Класс главной страницы и раздела «Вопросы о важном»
class ImportantQuestionPage(BasePage):
        
    @allure.step("Проскроллить к разделу «Вопросы о важном»")
    def scroll_to_faq_section(self):
        self.scroll_to_center(self.FAQ_HEADING)
    
    @allure.step("Ожидаем появления раздела «Вопросы о важном»")
    def wait_for_faq(self):
        self.find_visible_element(FaqPageLocators.FAQ_HEADING)

    @allure.step("Скроллит до элемента и проверяет, что он отображается")
    def is_element_visible_in_viewport(self, index: int):
        # Собираем локатор для панели ответа
        locator_tuple = (FaqPageLocators.TEXT_ANSWER[0], FaqPageLocators.TEXT_ANSWER[1].format(index=index))
        return super().is_element_visible_in_viewport(locator_tuple)

    @allure.step("Кликает по стрелочке вопроса с порядковым номером index (0–7)")
    def click_question(self, index: int):
        # Cкроллим к заголовку FAQ
        self.scroll_to_center(FaqPageLocators.FAQ_HEADING)
        
        # Формируем локатор кнопки вопроса с подстановкой индекса
        locator_button = (FaqPageLocators.BUTTON_QUESTION[0], FaqPageLocators.BUTTON_QUESTION[1].format(index=index))
        self.click_element(locator_button)

    @allure.step("Возвращает текст ответа вопроса с номером «{index}» после раскрытия")
    def get_answer_text(self, index: int) -> str:
        locator_answer = (FaqPageLocators.TEXT_ANSWER[0], FaqPageLocators.TEXT_ANSWER[1].format(index=index))
        return self.get_text(locator_answer)