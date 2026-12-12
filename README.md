
Project YandexPricticum Тестовые сценарии

Выпадающий список в разделе «Вопросы о важном». Тебе нужно проверить: когда нажимаешь на стрелочку, открывается соответствующий текст. Важно написать отдельный тест на каждый вопрос. Заказ самоката. Нужно проверить весь флоу позитивного сценария с двумя наборами данных. Проверить точки входа в сценарий, их две: кнопка «Заказать» вверху страницы и внизу. Из чего состоит позитивный сценарий: Нажать кнопку «Заказать». На странице две кнопки заказа. Заполнить форму заказа. Проверить, что появилось всплывающее окно с сообщением об успешном создании заказа. Проверить: если нажать на логотип «Самоката», попадёшь на главную страницу «Самоката». Проверить: если нажать на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена. Нужно написать тесты с разными данными: минимум два набора. Какие именно данные использовать — на твоё усмотрение. Сценарий общий, несмотря на разные точки входа: не нужно дважды тестировать каждую из них.

### Автотесты и отчётность

Проект содержит набор автотестов на критические сценарии оформления заказа самоката (заполнение формы, выбор станции метро, подтверждение заказа).

**Стек:** Python + pytest + Selenium + Allure  
**Подход:** Page Object Model, параметризация, устойчивые локаторы (без жёсткой привязки к хешированным классам).

### Как запустить

1. Активировать виртуальное окружение:
   - PowerShell: `.\venv\Scripts\Activate.ps1`
   - CMD: `venv\Scripts\activate.bat`
2. Установить зависимости: `pip install -r requirements.txt`
3. Запустить тесты: `pytest tests/ --alluredir=./allure-results`
4. Посмотреть отчёт: `allure serve ./allure-results`

## Локаторы 

    FAQ_HEADING - (By.XPATH, "//div[@class='Home_SubHeader__zwi_E' and text()='Вопросы о важном']")
    BUTTON_QUESTION -  (By.ID, "accordion__heading-{index}")
    TEXT_ANSWER - (By.ID, "accordion__panel-{index}")
    NAME_INPUT - (By.XPATH, "//input[@placeholder = '* Имя']")
    SURNAME_INPUT - (By.XPATH, "//input[@placeholder = '* Фамилия']")
    ADDRESS_INPUT - (By.XPATH, "//input[@placeholder = '* Адрес: куда привезти заказ']")
    STATION_INPUT - (By.XPATH, "//input[@placeholder = '* Станция метро']")
    PHONE_INPUT - (By.XPATH, "//input[@placeholder = '* Телефон: на него позвонит курьер']")
    NEXT_BUTTON -  (By.XPATH, "//button[text()='Далее']")
    HEAD_FORM -  (By.XPATH, "//div[contains(@class, 'Order_Header__BZXOb')]")
    PAGE_HEADING - (By.XPATH, "//div[contains(@class,'Order_Header__BZXFe')]")
    METRO_SUGGESTION - (By.XPATH, "//div[contains(@class, 'Order_Metro')]//li[contains(., '{value}')]")
    METRO_SUGGESTIONS_LIST -  (By.XPATH, "//ul[contains(@class, 'select-search__options')]")
    RENT_DATE_INPUT -  (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENT_PERIOD_FIELD -  (By.XPATH, "//div[contains(@class, 'Dropdown-root')]")  # выпадающий список срока
    RENT_PERIOD_OPTION - (By.XPATH, "//div[@role='option' and text()='{period}']")
    COLOR_LABEL_BY_ID - (By.XPATH, "//label[@for='{color_id}']")
    COMMENT_INPUT - (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON_IN_CONTAINER -  (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[normalize-space(text())='Заказать']")
    CONFIRM_YES_BUTTON -  (By.XPATH, "//button[normalize-space(text())='Да']")
    ORDER_SUCCESS_HEADER - (By.XPATH, "//div[normalize-space(text())='Хотите оформить заказ?']")
    BUTTON_ORDER -  (By.XPATH,"//button[normalize-space(text())='Посмотреть статус']")
    SUCCESS_WINDOW -  (By.XPATH, "//div[contains(@class, 'Order_Modal')]//div[text()='Заказ оформлен']")
    LOGIN_BUTTON -  (By.XPATH, "//button[text()='Войти']")
    BUTTON_CAMOKAT -  (By.XPATH, "//a[@class = 'Header_LogoScooter__3lsAR']")
    BUTTON_YANDEX - (By.XPATH, "//a[@class = 'Header_LogoYandex__3TSOI']")
    BLOCK_HEADER_ORDER -  (By.XPATH, "//button[@class = 'Button_Button__ra12g']")

## Файлы  страниц
    page_button_order.py
    page_main_and_important_quetion.py
    page_order.py

## Файлы данных
important_quetion_data.py - Содержит информацию о вопросах и шаблонных ответах. 
order_data.py - Персональных данные 2 заказчиков
page_order.py - Сведения о заказе

## Файлы тестов
test_order.py - Проверка всего флоу позитивного сценария с двумя наборами данных. Проверить точки входа в сценарий, их две: кнопка «Заказать» вверху страницы и внизу
test_page_important_quetion.py - Выпадающий список в разделе «Вопросы о важном». Проверки: когда нажимаешь на стрелочку, открывается соответствующий текст. Важно написать отдельный тест на каждый вопрос.

## Результаты автотестов (Allure)

Покрытие критических сценариев подтверждено автотестами. Примеры отчётов:

![Allure summary](assets/overview.png)
![Failed test with attachments](assets/behavior.png)

Отчёт генерируется командой: `allure serve ./allure-results`.

