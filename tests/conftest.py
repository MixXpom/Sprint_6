import pytest
import allure
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from pages.important_question_page import ImportantQuestionPage

@pytest.fixture
def driver():
    """Запускает Firefox перед тестом и закрывает его после."""
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def wait(driver):
    """Явное ожидание для каждого теста, завязанное на текущий драйвер."""
    return WebDriverWait(driver, 15)

@allure.title("Открыть страницу FAQ и дождаться раздела «Вопросы о важном»")
@pytest.fixture
def faq_page(driver, wait):
    """Открывает страницу и ждёт появления раздела FAQ перед каждым тестом."""
    page = ImportantQuestionPage(driver, wait)
    page.open()
    page.wait_for_faq()
    return page
