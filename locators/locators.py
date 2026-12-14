from selenium.webdriver.common.by import By

class FaqPageLocators: 
        # создай локатор для поля опросов и ответов
    FAQ_HEADING = (By.XPATH, "//div[@class='Home_SubHeader__zwi_E' and text()='Вопросы о важном']")
    BUTTON_QUESTION = (By.ID, "accordion__heading-{index}")
    TEXT_ANSWER = (By.ID, "accordion__panel-{index}")
     
class OrderPageLocators:

 # Первый шаг формы: «Данные заказчика самаката»
    NAME_INPUT = (By.XPATH, "//input[@placeholder = '* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder = '* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder = '* Адрес: куда привезти заказ']")
    STATION_INPUT = (By.XPATH, "//input[@placeholder = '* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Телефон: на него позвонит курьер')]")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    HEAD_FORM = (By.XPATH, "//div[contains(@class, 'Order_Header__BZXOb')]")
    PAGE_HEADING = (By.XPATH, "//div[contains(@class,'Order_Header__BZXFe')]")
                    
 # Подсказка в выпадающем списке станций метро (value: название станции)
    METRO_SUGGESTION = (By.XPATH, "//div[contains(@class, 'Order_Metro')]//li[contains(., '{value}')]")
    METRO_SUGGESTIONS_LIST = (By.XPATH, "//ul[contains(@class, 'select-search__options')]")


    # Второй шаг формы: «Про аренду»
    RENT_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")

    # Если нет placeholder — попробуй: (By.CSS_SELECTOR, ".Dropdown-trigger input")

    RENT_PERIOD_FIELD = (By.CSS_SELECTOR, ".Dropdown-root .Dropdown-control[aria-haspopup='listbox']")

    # ЛЮБОЙ пункт списка (для проверки, что дропдаун открылся)
    ANY_RENT_PERIOD_OPTION = (By.CSS_SELECTOR, ".Dropdown-option[role='option']")

    # Конкретная опция по тексту
    RENT_PERIOD_OPTION = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and contains(normalize-space(text()), '{period}')]")
        #ANY_RENT_PERIOD_OPTION = (By.CSS_SELECTOR, "div[role='option']")
    #RENT_PERIOD_OPTION = (By.XPATH, "//div[@role='option' and text()='{period}']")
    COLOR_LABEL_BY_ID = (By.XPATH, "//label[@for='{color_id}']")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON_IN_CONTAINER = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[normalize-space(text())='Заказать']")
    # Подтверждение заказа
    CONFIRM_YES_BUTTON = (By.XPATH, "//button[normalize-space(text())='Да']")
    ORDER_SUCCESS_HEADER = (By.XPATH, "//div[normalize-space(text())='Хотите оформить заказ?']")
    BUTTON_ORDER =  (By.XPATH,"//button[normalize-space(text())='Посмотреть статус']")
    SUCCESS_WINDOW = (By.XPATH, "//div[contains(@class, 'Order_Modal')]//div[text()='Заказ оформлен']")

class MainPageLocators:

    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    BUTTON_CAMOKAT = (By.XPATH, "//a[@class = 'Header_LogoScooter__3lsAR']")
    BUTTON_YANDEX = (By.XPATH, "//a[@class = 'Header_LogoYandex__3TSOI']")
    BLOCK_HEADER_ORDER = (By.XPATH, "//button[@class = 'Button_Button__ra12g']")
    BUTTON_ORDER_MIDDLE = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[normalize-space(text())='Заказать']")