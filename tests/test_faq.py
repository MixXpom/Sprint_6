import allure
import pytest
from data.important_question_data import QUESTIONS, EXPECTED_ANSWERS
from locators.locators import FaqPageLocators


@allure.feature("FAQ: Вопросы о важном")
class TestFAQ:
    """Тесты для раздела FAQ с параметризацией по вопросам."""
    
    @allure.title("FAQ: вопрос №{index} «{question}» открывает свой ответ")
    @pytest.mark.parametrize("index, question, expected_answer", [
        (i, QUESTIONS[i], EXPECTED_ANSWERS[i]) for i in range(len(QUESTIONS))
    ])
    def test_faq_question_opens_answer(self, faq_page, index, question, expected_answer):
        # Базовый скролл к заголовку FAQ уже сделан в wait_for_faq + scroll_to_center в тесте заголовка.
        faq_page.scroll_to_center(FaqPageLocators.FAQ_HEADING)

        faq_page.click_question(index)
        answer = faq_page.get_answer_text(index)

        assert expected_answer in answer, (
            f"Текст ответа на вопрос «{question}» не совпал с шаблоном.\n"
            f"Ожидали фрагмент: {expected_answer!r}\n"
            f"Получили: {answer!r}"
        )