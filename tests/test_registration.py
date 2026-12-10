from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators as locators 
from generate_logins_passwords import generate_unique_email, generate_password
from logins_and_passwords import name, wrong_name, wrong_password
from links import register

class TestLogin:
    #Успешная регистрация
    def test_registration(self, driver):
        driver.get(register())
        email = generate_unique_email()
        password = generate_password()
        driver.find_element(*locators.NAME_INPUT).send_keys(name())
        driver.find_element(*locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
        wait = WebDriverWait(driver, 20)
        reg_click = wait.until(expected_conditions.element_to_be_clickable(locators.REGISTER_BUTTON))
        reg_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'                              

    #Ошибка для неккоректоного пароля
    def test_wrong_password(self, driver):
        driver.get(register())
        email = generate_unique_email()
        driver.find_element(*locators.NAME_INPUT).send_keys(wrong_name())
        driver.find_element(*locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(wrong_password())
        wait = WebDriverWait(driver, 20)
        reg_click = wait.until(expected_conditions.element_to_be_clickable(locators.REGISTER_BUTTON))
        reg_click.click()
        wait = WebDriverWait(driver, 20)
        error_message = wait.until(expected_conditions.visibility_of_element_located(locators.PASSWORD_ERROR_MESSAGE))
        assert error_message.is_displayed()    
    