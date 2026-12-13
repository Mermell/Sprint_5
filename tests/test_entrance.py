from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators as locators 
from logins_and_passwords import log_email, log_password
from links import main, register, login


class TestEntrance:
    #вход по кнопке «Войти в аккаунт» на главной
    def test_entrance_main(self, driver):
        driver.get(main())
        wait = WebDriverWait(driver, 20)
        entrance_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_ACCOUNT))
        entrance_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM)) 
        driver.find_element(*locators.EMAIL_INPUT).send_keys(log_email())
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(log_password())
        wait = WebDriverWait(driver, 20)
        entrance_button_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_BUTTON))
        entrance_button_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'

    #вход через кнопку «Личный кабинет»
    def test_entrance_account(self, driver):
        driver.get(main())
        wait = WebDriverWait(driver, 20)
        acc_button_click = wait.until(expected_conditions.element_to_be_clickable(locators.ACCOUNT_BUTTON))
        acc_button_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))   
        driver.find_element(*locators.EMAIL_INPUT).send_keys(log_email())
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(log_password())
        wait = WebDriverWait(driver, 20)
        entrance_button_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_BUTTON))
        entrance_button_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'

    #вход через кнопку в форме регистрации
    def test_entrance_registration(self, driver):
        driver.get(register())
        wait = WebDriverWait(driver, 20)
        entrance_reg_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_REG))
        entrance_reg_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        driver.find_element(*locators.EMAIL_INPUT).send_keys(log_email())
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(log_password())
        wait = WebDriverWait(driver, 20)
        entrance_button_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_BUTTON))
        entrance_button_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'
                             

    #вход через кнопку в форме восстановления пароля
    def test_entrance_re_password(self, driver):
        driver.get(login())
        wait = WebDriverWait(driver, 20)
        re_password_click = wait.until(expected_conditions.element_to_be_clickable(locators.RE_PASSWORD))
        re_password_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.FORM_REPASSWORD)) 
        wait = WebDriverWait(driver, 20)
        entrance_reg_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_REG))
        entrance_reg_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        driver.find_element(*locators.EMAIL_INPUT).send_keys(log_email())
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(log_password())
        wait = WebDriverWait(driver, 20)
        entrance_button_click = wait.until(expected_conditions.element_to_be_clickable(locators.ENTRANCE_BUTTON))
        entrance_button_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'
    