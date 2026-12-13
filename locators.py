from selenium.webdriver.common.by import By

NAME_INPUT = (By.XPATH, "//label[text()='Имя']//following-sibling::input") #Поле "Имя" на странице регистрации
EMAIL_INPUT = (By.XPATH, "//label[text()='Email']//following-sibling::input") #Поле "Email" 
REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Зарегистрироваться']") #Кнопка "Зарегистрироваться" на странице регистрации
ENTRANCE_BUTTON = (By.XPATH, "//*[normalize-space()='Войти']") # Кнопка "Войти" на странице входа
PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']//following-sibling::input") #Поле "Пароль" 
CONSTRUCTOR_BUTTON = (By.XPATH, "//*[normalize-space()='Конструктор']") #Кнопка "Конструктор" 
LOGO = (By.XPATH, "//header//a[@href='/' and not (normalize-space())]") #Логотип Stellar Burgers
ACCOUNT_BUTTON = (By.XPATH, "//*[normalize-space()='Личный Кабинет']") # Кнопка личный кабинет                 
EXIT_BUTTON = (By.XPATH, "//button[normalize-space()='Выход']") #Кнопка "Выход" 
ENTRANCE_ACCOUNT = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]") #Кнопка "Войти в аккаунт"
RE_PASSWORD = (By.XPATH, "//*[normalize-space()='Восстановить пароль']")#Кнопка 'Восстановить пароль'
RECOVER = (By.XPATH,"//button[normalize-space()='Восстановить']") #Кнопка 'Восстановить'
CODE_FROM_EMAIL = (By.NAME, "Введите код из письма") #Поле 'Введите код из письма'
SAVE_BUTTON = (By.XPATH,"//button[normalize-space()='Сохранить']") #Кнопка 'Сохранить'
BREAD = (By.XPATH, "//div[contains(@class, 'tab_tab__') and contains(., 'Булки')]") #Таб по "Булки"
SAUCE = (By.XPATH, "//div[contains(@class, 'tab_tab__') and contains(., 'Соусы')]") #Таб по "Соусы"
FILLING = (By.XPATH, "//div[contains(@class, 'tab_tab__') and contains(., 'Начинки')]") #Таб по "Начинки"
BREAD_ACTIVE = (By.XPATH, "//div[contains(@class, 'type_current') and contains(., 'Булки')]") #Раздел "Булки"
SAUCE_ACTIVE = (By.XPATH, "//div[contains(@class, 'type_current') and contains(., 'Соусы')]") #Раздел "Соусы"
FILLING_ACTIVE = (By.XPATH, "//div[contains(@class, 'type_current') and contains(., 'Начинки')]") #Раздел "Начинки"
CONSTRUCTOR_SECTION = (By.XPATH, "//div[contains(@class, 'BurgerIngredients_ingredients')]") #Секция "Соберите бургер"
LOGIN_FORM = (By.XPATH, "//*[normalize-space()='Вход']") #Страница входа
PASSWORD_ERROR_MESSAGE = (By.XPATH, "//p[normalize-space()='Некорректный пароль']") #Сообщение "Некорректный пароль"
PROFILE = (By.XPATH, "//*[normalize-space()='Профиль']")#"Профиль" на странице личного каинета
FORM_REPASSWORD = (By.XPATH, "//*[normalize-space()='Восстановление пароля']") #"Восстановление пароля" на странице восстановления пароля
ENTRANCE_REG = (By.XPATH, "//a[text()='Войти']") #Кнопка 'Войти' на странице регистрации

