import allure

from data.important_quetion_data import QUESTIONS, EXPECTED_ANSWERS
from pages.page_main_and_important_quetion import ImportantQuestionPage
from locators import FaqPageLocators

class TestFAQTekst:


    
    @allure.title("FAQ: заголовок раздела отображается после прокрутки")
    def test_faq_heading_visible(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()

        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)

        assert visible, "Заголовок «Вопросы о важном» не отображается после прокрутки"

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[0]))
    def test_faq_question_cost(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(0, wait)
        answer = faq_page.get_answer_text(0, wait)

        assert EXPECTED_ANSWERS[0] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[0]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[0]!r}\n"
            f"Получили: {answer!r}"
        )

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[1]))
    def test_faq_question_multiple_scooters(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(1, wait)
        answer = faq_page.get_answer_text(1, wait)

        assert EXPECTED_ANSWERS[1] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[1]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[1]!r}\n"
            f"Получили: {answer!r}"
        )

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[2]))
    def test_faq_question_rent_time(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(2, wait)
        answer = faq_page.get_answer_text(2, wait)

        assert EXPECTED_ANSWERS[2] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[2]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[2]!r}\n"
            f"Получили: {answer!r}"
        )

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[3]))
    def test_faq_question_order_today(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(3, wait)
        answer = faq_page.get_answer_text(3, wait)

        assert EXPECTED_ANSWERS[3] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[3]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[3]!r}\n"
            f"Получили: {answer!r}"
        )

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[4]))
    def test_faq_question_extend_return(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(4, wait)
        answer = faq_page.get_answer_text(4, wait)

        assert EXPECTED_ANSWERS[4] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[4]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[4]!r}\n"
            f"Получили: {answer!r}"
        )

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[5]))
    def test_faq_question_charging(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(5, wait)
        answer = faq_page.get_answer_text(5, wait)

        assert EXPECTED_ANSWERS[5] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[5]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[5]!r}\n"
            f"Получили: {answer!r}"
        )

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[6]))
    def test_faq_question_cancel(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(6, wait)
        answer = faq_page.get_answer_text(6, wait)

        assert EXPECTED_ANSWERS[6] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[6]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[6]!r}\n"
            f"Получили: {answer!r}"
        )

    @allure.title("FAQ: вопрос «{}» открывает свой ответ".format(QUESTIONS[7]))
    def test_faq_question_outside_mkad(self, driver, wait):
        faq_page = ImportantQuestionPage(driver)
        faq_page.open()
        faq_page.wait_for_faq(wait)
        faq_page.scroll_to_element(FaqPageLocators.FAQ_HEADING)
        visible = faq_page.is_element_visible_in_viewport(FaqPageLocators.FAQ_HEADING, wait)
        faq_page.click_question(7, wait)
        answer = faq_page.get_answer_text(7, wait)

        assert EXPECTED_ANSWERS[7] in answer, (
            f"Текст ответа на вопрос «{QUESTIONS[7]}» не совпал с шаблоном.\n"
            f"Ожидали: {EXPECTED_ANSWERS[7]!r}\n"
            f"Получили: {answer!r}"
        )