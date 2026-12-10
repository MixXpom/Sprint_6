from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urls import URL_MAIN



# класс главной страницы
class ImportantQuestionPage:

    URL = URL_MAIN 
    

    def __init__(self, driver):
           self.driver = driver
   
    def open(self):
           self.driver.get(self.URL)

    # нажимаем на кнопу Куки
    
  
       # ожидаем появление поля «Вопросы о главном»
    def scroll_to_element(self,  block_quetion):
        """Скроллит страницу так, чтобы элемент оказался по центру окна."""
        element = self.driver.find_element(*block_quetion)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    def is_element_visible_in_viewport(self, block_quetion, wait):
        """Скроллит до элемента и проверяет, что он отображается."""
        self.scroll_to_element(block_quetion)
        return wait.until(EC.visibility_of_element_located(block_quetion)).is_displayed()

