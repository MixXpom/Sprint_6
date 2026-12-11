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
    PHONE_INPUT = (By.XPATH, "//input[@placeholder = '* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    HEAD_FORM = (By.XPATH, "//div[contains(@class, 'Order_Header__BZXOb')]")
    PAGE_HEADING = (By.XPATH, "//div[contains(@class,'Order_Header__BZXFe')]")
                    
 # Подсказка в выпадающем списке станций метро (value: название станции)
    METRO_SUGGESTION = (By.XPATH, "//div[contains(@class, 'Order_Metro')]//li[contains(., '{value}')]")
  #  STATION_CHOICE = (By.XPATH, "//button[contains(@class, 'Order_SelectOption')][.//div[normalize-space()='Красные Ворота']]")
    METRO_SUGGESTIONS_LIST = (By.XPATH, "//ul[contains(@class, 'select-search__options')]")


    # Второй шаг формы: «Про аренду»
    RENT_DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    #day_locator = (By.XPATH, f"//div[contains(@class,'react-datepicker')]//div[@aria-label='{day}-{month}-{year}']")
    RENT_PERIOD_FIELD = (By.XPATH, "//div[contains(@class, 'Dropdown-root')]")  # выпадающий список срока

    RENT_PERIOD_OPTION = (By.XPATH, "//div[@role='option' and text()='{period}']")
    COLOR_LABEL_BY_ID = (By.XPATH, "//label[@for='{color_id}']")
    #COLOR_CHECKBOX = (By.XPATH, "//div[contains(@class,'Checkbox_Label') and normalize-space(text())='{color}']")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON_IN_CONTAINER = (By.CSS_SELECTOR, ".Order_Buttons__1xGrp button[normalize-space(text())='Заказать']")
    # Подтверждение заказа
    CONFIRM_YES_BUTTON = (By.XPATH, "//button[normalize-space(text())='Да']")
    SUCCESS_WINDOW = (By.XPATH, "//div[contains(@class, 'Order_Modal')]//div[text()='Заказ оформлен']")

class MainPageLocators:

    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    BUTTON_CAMOKAT = (By.XPATH, "//a[@class = 'Header_LogoScooter__3lsAR']")
    BUTTON_YANDEX = (By.XPATH, "//a[@class = 'Header_LogoYandex__3TSOI']")
    BLOCK_HEADER_ORDER = (By.XPATH, "//button[@class = 'Button_Button__ra12g']")
    BUTTON_ORDER = (By.XPATH, "//button[@class = 'Button_Button__ra12g Button_UltraBig__UU3Lp']")

#button_quetion_1 = (By.XPATH, "//div[@id='accordion__heading-0' and text()='Сколько это стоит? И как оплатить?']")
#button_quetion_2 = (By.XPATH, "//div[@id='accordion__heading-1' and text()='Хочу сразу несколько самокатов! Так можно?']")
#button_quetion_3 = (By.XPATH, "//div[@id='accordion__heading-2' and text()='Как рассчитывается время аренды?']")
#button_quetion_4 = (By.XPATH, "//div[@id='accordion__heading-3' and text()='Можно ли заказать самокат прямо на сегодня?']")
#button_quetion_5 = (By.XPATH, "//div[@id='accordion__heading-4' and text()='Можно ли продлить заказ или вернуть самокат раньше?']")
#button_quetion_6 = (By.XPATH, "//div[@id='accordion__heading-5' and text()='Вы привозите зарядку вместе с самокатом?']")
#button_quetion_7 = (By.XPATH, "//div[@id='accordion__heading-6' and text()='Можно ли отменить заказ?']")
#button_quetion_8 = (By.XPATH, "//div[@id='accordion__heading-7' and text()='Я жизу за МКАДом, привезёте?']")
#button_kuki = (By.XPATH, "//button[@class='App_CookieButton__3cvqF' and text()='да все привыкли']")