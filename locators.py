from selenium.webdriver.common.by import By

NAME_INPUT = (By.XPATH, "//label[text()='Имя']//following-sibling::input") #Поле "Имя" на странице регистрации
EMAIL_INPUT = (By.XPATH, "//label[text()='Email']//following-sibling::input") #Поле "Email" 
REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Зарегистрироваться']") #Кнопка "Зарегистрироваться" на странице регистрации
ENTRANCE_BUTTON = (By.XPATH,"//button[normalize-space()='Войти']") # Кнопка "Войти" на странице входа
PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']//following-sibling::input") #Поле "Пароль" 
CONSTRUCTOR_BUTTON = (By.XPATH,"//*[normalize-space()='Конструктор']") #Кнопка "Конструктор" 
SIGN = (By.XPATH, "//a[.//svg]") #Логотип Stellar Burgers
ACCOUNT_BUTTON = (By.XPATH,"//*[normalize-space()='Личный Кабинет']") #Кнопка личный кабинет 
EXIT_BUTTON = (By.XPATH,"//*[normalize-space()='Выход']") #Кнопка "Выход" 
ENTRANCE_ACCOUNT = (By.XPATH,"//button[normalize-space()='Войти в аккаунт']") #Кнопка "Войти в аккаунт"
RE_PASSWORD = (By.XPATH, "//a[text()='Восстановить пароль']")#Кнопка 'Восстановить пароль'
RECOVER = (By.XPATH,"//button[normalize-space()='Восстановить']") #Кнопка 'Восстановить'
CODE_FROM_EMAIL = (By.NAME, "Введите код из письма") #Поле 'Введите код из письма'
SAVE_BUTTON = (By.XPATH,"//button[normalize-space()='Сохранить']") #Кнопка 'Сохранить'
BREAD = (By.XPATH, "//*[normalize-space()='Булки']") #Таб по "Булки"
SAUCE = (By.XPATH, "//*[normalize-space()='Соусы']") #Таб по "Соусы"
FILLING = (By.XPATH, "//*[normalize-space()='Начинки'") #Таб по "Начинки"
BREAD_CARD = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient') and contains(., 'Булкa')]") #Раздел "Булки"
SOUCE_CARD = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient') and contains(., 'Соус')]") #Раздел "Соусы"
FILLING_CARD = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient') and contains(., 'Начинкa')]") #Раздел "Начинки"  
CONSTRUCTOR_SECTION = (By.CSS_SELECTOR, ".BurgerIngredients_ingredients") #Секция "Соберите бургер"
LOGIN_FORM = (By.CSS_SELECTOR, ".Auth_login") #Страница входа
PASSWORD_ERROR_MESSAGE = (By.XPATH, "//p[normalize-space()='Некорректный пароль']") #Сообщение "Некорректный пароль"
PROFILE = (By.XPATH, "//a[normalize-space()='Профиль']")#"Профиль" на странице личного каинета
FORM_REPASSWORD = (By.XPATH, "//form[.//h2[text()='Восстановление пароля']]") #"Восстановление пароля" на странице восстановления пароля

