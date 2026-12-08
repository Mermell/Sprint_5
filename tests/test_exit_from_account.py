from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators 
from generate_logins_passwords import generate_password

class TestExit:
    #Выход из аккаунта
    def test_exit(self, driver):
        driver.get('https://stellarburgers.education-services.ru/')
        password = generate_password()
        driver.find_element(*locators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))  
        driver.find_element(*locators.EMAIL_INPUT).send_keys("anna_kiseleva_59_160@gmail.com")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*locators.ENTRANCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        driver.find_element(*locators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.PROFILE))
        driver.find_element(*locators.EXIT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
    
