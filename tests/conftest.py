import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait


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
