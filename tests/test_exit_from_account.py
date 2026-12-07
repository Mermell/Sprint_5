from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
import locators 
from generate_logins_passwords import generate_password

class TestExit:
    #Выход из аккаунта
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/')
    password = generate_password()
    driver.find_element(*locators.ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))  
    driver.find_element(*locators.EMAIL_INPUT).send_keys("anna_kiseleva_59_160@gmail.com")
    driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*locators.ENTRANCE_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "BurgerIngredients_ingredients__1N8v2")))
    driver.find_element(*locators.ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "Account_listItem__35dAP")))
    driver.find_element(*locators.EXIT_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_form__3qKeq.mb-20")))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
    driver.quit()
