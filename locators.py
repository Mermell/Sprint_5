from selenium.webdriver.common.by import By

NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following::input[@name='name']") #Поле "Имя" на странице регистрации
EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following::input[@name='name']") #Поле "Email" 
REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Зарегистрироваться']") #Кнопка "Зарегистрироваться" на странице регистрации
ENTRANCE_BUTTON = (By.XPATH,"//button[normalize-space()='Войти']") # Кнопка "Войти" на странице входа
PASSWORD_INPUT = (By.NAME, "Пароль") #Поле "Пароль" 
CONSTRUCTOR_BUTTON = (By.XPATH,"//*[normalize-space()='Конструктор']") #Кнопка "Конструктор" 
SIGN = (By.XPATH, "//a[@href='/']") #Логотип Stellar Burgers
ACCOUNT_BUTTON = (By.XPATH,"//*[normalize-space()='Личный Кабинет']") #Кнопка личный кабинет 
EXIT_BUTTON = (By.XPATH,"//*[normalize-space()='Выход']") #Кнопка "Выход" 
ENTRANCE_ACCOUNT = (By.XPATH,"//button[normalize-space()='Войти в аккаунт']") #Кнопка "Войти в аккаунт"
RE_PASSWORD = (By.XPATH, "//a[@href='Восстановить пароль']") #Кнопка 'Восстановить пароль'
RECOVER = (By.XPATH,"//button[normalize-space()='Восстановить']") #Кнопка 'Восстановить'
CODE_FROM_EMAIL = (By.NAME, "Введите код из письма") #Поле 'Введите код из письма'
SAVE_BUTTON = (By.XPATH,"//button[normalize-space()='Сохранить']") #Кнопка 'Сохранить'
BREAD = (By.XPATH, "//*[normalize-space()='Булки']") #Таб по "Булки"
SAUCE = (By.XPATH, "//*[normalize-space()='Соусы']") #Таб по "Соусы"
FILLING = (By.XPATH, "//*[normalize-space()='Начинки'") #Таб по "Начинки"
BREAD_CARD = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__1TVf6') and contains(., 'Булки')]") #Раздел "Булки"
SOUCE_CARD = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__1TVf6') and contains(., 'Соус')]") #Раздел "Соусы"
FILLING_CARD = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__1TVf6') and contains(., 'Начинки')]") #Раздел "Начинки"  

