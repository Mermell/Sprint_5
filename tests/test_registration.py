from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
import locators 
from generate_logins_passwords import generate_unique_email, generate_password

class TestLogin:
    #Успешная регистрация
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/register')
    email = generate_unique_email()
    password = generate_password()
    driver.find_element(*locators.NAME_INPUT).send_keys("Anna")
    driver.find_element(*locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*locators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/login'                              
    driver.quit()

    #Ошибка для неккоректоного пароля
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/register')
    email = generate_unique_email()
    driver.find_element(*locators.NAME_INPUT).send_keys("Wrong_password")
    driver.find_element(*locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.PASSWORD_INPUT).send_keys('pass')
    driver.find_element(*locators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/login'    
    driver.quit()