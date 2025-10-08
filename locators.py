
from selenium.webdriver.common.by import By
#Cтартовая страница

#Кнопка "Войти в аккаунт"
MAIN_LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']") 
#Кнопка "Личный кабинет"
PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']") 
#Логотип "stellar burgers"
HEAD_LOGO = (By.XPATH, "//a[@href='/']")
#Кнопка "Конструктор"
CONSTRUCTION_LINK = (By.XPATH, ".//p[text()='Конструктор']")

#Регистрация

#Поле ввода для имени
REG_NAME_INPUT = (By.XPATH, "//fieldset[1]//input[@name='name']")
#Поле ввода для email
REG_EMAIL_INPUT = (By.XPATH, "//fieldset[2]//input[@name='name']")
#Поле ввода для пароля
REG_PASSWORD_INPIT =  (By.XPATH, "//input[@name='Пароль']") 
#Надпись "Зарегистрироваться"
REG_SUBMIT_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
#Кнопка "Зарегистрироваться"
REG_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
#Надпись "Войти"
REG_LOGIN_LINK = (By.XPATH, "//a[text()='Войти']") 

#Вход 

#Поле ввода для email
LOGIN_EMAIL_INPUT = (By.XPATH, "//input[@name='name']") 
#Поле ввода для пароля
LOGIN_PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
#Кнопка "Войти"
LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")
#Кнопка "Восстановить пароль"
LOGIN_RESTORE_LINK =  (By.XPATH, "//a[text()='Восстановить пароль']") 

#Конструктор 

#Кнопка "Булки"
BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
#Кнопка "Соусы"
SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
#Кнопка "Начинки"
FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")
#Показывает какая кнопка из конструкторов активна (на какую кнопку нажали)
CURRENT_SECTION_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]")
#Кнопка "Выход"
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
#Кнопка "Оформить заказ"
ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
#Сообщение об ошибке 
ERROR_MESSAGE = (By.CLASS_NAME, "input__error")

 