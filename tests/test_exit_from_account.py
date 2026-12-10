from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators 
from logins_and_passwords import log_email, log_password
from links import main

class TestExit:
    #Выход из аккаунта
    def test_exit(self, driver):
        driver.get(main())
        wait = WebDriverWait(driver, 20)
        acc_click = wait.until(expected_conditions.element_to_be_clickable(locators.ACCOUNT_BUTTON))
        acc_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))  
        driver.find_element(*locators.EMAIL_INPUT).send_keys(log_email())
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(log_password())
        wait = WebDriverWait(driver, 20)
        entrance_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_BUTTON))
        entrance_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        wait = WebDriverWait(driver, 20)
        acc_click = wait.until(expected_conditions.element_to_be_clickable(locators.ACCOUNT_BUTTON))
        acc_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.PROFILE))
        wait = WebDriverWait(driver, 20)
        ex_click = wait.until(expected_conditions.element_to_be_clickable(locators.EXIT_BUTTON))
        ex_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
    
