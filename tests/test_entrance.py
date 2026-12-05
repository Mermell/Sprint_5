from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
import locators 
from generate_logins_passwords import generate_password

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/')
password = generate_password()
driver.find_element(By.XPATH,"//button[normalize-space()='Войти в аккаунт']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/login'   
driver.find_element(By.CSS_SELECTOR, ".text.input__textfield.text_type_main-default").send_keys("anna_kiseleva_59_160@gmail.com")
driver.find_element(By.NAME, "Пароль").send_keys(password)
driver.find_element(*locators.ENTRANCE_BUTTON).click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".text.text_type_main-large.mb-5.mt-10")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/'
driver.quit()

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/')
password = generate_password()
driver.find_element(By.XPATH,"//*[normalize-space()='Личный Кабинет']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/login'   
driver.find_element(By.CSS_SELECTOR, ".text.input__textfield.text_type_main-default").send_keys("anna_kiseleva_59_160@gmail.com")
driver.find_element(By.NAME, "Пароль").send_keys(password)
driver.find_element(*locators.ENTRANCE_BUTTON).click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".text.text_type_main-large.mb-5.mt-10")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/'
driver.quit()

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/register')
password = generate_password()
driver.find_element(*locators.NAME_INPUT).send_keys("Gogol")
driver.find_element(*locators.EMAIL_INPUT).send_keys("gogolfatcat@gmail.com")
driver.find_element(By.NAME, "Пароль").send_keys(password)
driver.find_element(*locators.REGISTER_BUTTON).click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
driver.find_element(By.CSS_SELECTOR, ".text.input__textfield.text_type_main-default").send_keys("gogolfatcat@gmail.com")
driver.find_element(By.NAME, "Пароль").send_keys(password)
driver.find_element(*locators.ENTRANCE_BUTTON).click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".text.text_type_main-large.mb-5.mt-10")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/'
driver.quit()                              

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/login')
driver.find_element(By.XPATH, "//a[@href='Восстановить пароль']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "Auth_login__3hAey")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/forgot-password'   
driver.find_element(By.CSS_SELECTOR, ".text.input__textfield.text_type_main-default").send_keys("anna_kiseleva_59_160@gmail.com")   
driver.find_element(By.XPATH,"//button[normalize-space()='Восстановить']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))
driver.find_element(By.NAME, "Пароль").send_keys("gogolfatcat")
driver.find_element(By.NAME, "Введите код из письма").send_keys("12345")
driver.find_element(By.XPATH,"//button[normalize-space()='Сохранить']").click()
assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
driver.find_element(By.NAME, "Email").send_keys("anna_kiseleva_59_160@gmail.com")
driver.find_element(By.NAME, "Пароль").send_keys("gogolfatcat")
driver.find_element(*locators.ENTRANCE_BUTTON).click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".text.text_type_main-large.mb-5.mt-10")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/'
driver.quit() 