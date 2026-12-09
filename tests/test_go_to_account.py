from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators as locators 

class TestAccount:
    #Переход в личный кабинет
    def test_go_account(self, driver):
        driver.get('https://stellarburgers.education-services.ru/')
        driver.find_element(*locators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        driver.find_element(*locators.EMAIL_INPUT).send_keys("anna_kiseleva_59_165@gmail.com")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys('annapassword')
        driver.find_element(*locators.ENTRANCE_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        driver.find_element(*locators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.PROFILE))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/account/profile'