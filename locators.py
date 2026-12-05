from selenium.webdriver.common.by import By

NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following::input[@name='name']") #Поле "Имя" на странице регистрации
EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following::input[@name='name']") #Поле "Email" на странице регистрации
REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Зарегистрироваться']") #Кнопка "Зарегистрироваться" на странице регистрации
ENTRANCE_BUTTON = (By.XPATH,"//button[normalize-space()='Войти']") # Кнопка "Войти" на странице входа
