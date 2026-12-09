from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators as locators 
from generate_logins_passwords import generate_unique_email, generate_password

class TestLogin:
    #Успешная регистрация
    def test_registration(self, driver):
        driver.get('https://stellarburgers.education-services.ru/register')
        email = generate_unique_email()
        password = generate_password()
        driver.find_element(*locators.NAME_INPUT).send_keys("Anna")
        driver.find_element(*locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*locators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'                              

    #Ошибка для неккоректоного пароля
    def test_wrong_password(self, driver):
        driver.get('https://stellarburgers.education-services.ru/register')
        email = generate_unique_email()
        driver.find_element(*locators.NAME_INPUT).send_keys("Wrong_password")
        driver.find_element(*locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys('pass')
        driver.find_element(*locators.REGISTER_BUTTON).click()
        wait = WebDriverWait(driver, 20)
        error_message = wait.until(expected_conditions.visibility_of_element_located(locators.PASSWORD_ERROR_MESSAGE))
        assert error_message.is_displayed()    
    