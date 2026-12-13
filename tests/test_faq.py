import allure
import pytest
from data.important_question_data import QUESTIONS, EXPECTED_ANSWERS
from pages.important_question_page import ImportantQuestionPage
from locators.locators import FaqPageLocators


@allure.feature("FAQ: Вопросы о важном")
class TestFAQ:
    """Тесты для раздела FAQ с параметризацией по вопросам."""

    @pytest.fixture(autouse=True)
    def setup_faq_page(self, driver, wait):
        """Автоматически открывает страницу и ждёт появления раздела FAQ перед каждым тестом."""
        page = ImportantQuestionPage(driver,wait)
        page.open()
        page.wait_for_faq()  # ждёт видимости заголовка FAQ
        yield page

    
    @allure.title("FAQ: вопрос №{index} «{question}» открывает свой ответ")
    @pytest.mark.parametrize("index, question, expected_answer", [
        (i, QUESTIONS[i], EXPECTED_ANSWERS[i]) for i in range(len(QUESTIONS))
    ])
    def test_faq_question_opens_answer(self, setup_faq_page, index, question, expected_answer):
        page = setup_faq_page

        # Базовый скролл к заголовку FAQ уже сделан в wait_for_faq + scroll_to_center в тесте заголовка.
        # Но для надёжности можно явно скроллить к заголовку перед кликом:
        page.scroll_to_center(FaqPageLocators.FAQ_HEADING)

        page.click_question(index)
        answer = page.get_answer_text(index)

        assert expected_answer in answer, (
            f"Текст ответа на вопрос «{question}» не совпал с шаблоном.\n"
            f"Ожидали фрагмент: {expected_answer!r}\n"
            f"Получили: {answer!r}"
        )