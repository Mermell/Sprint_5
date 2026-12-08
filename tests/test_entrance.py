from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators as locators 
from generate_logins_passwords import generate_password

class TestEntrance:
    #вход по кнопке «Войти в аккаунт» на главной
    def test_entrance_main(self, driver):
        driver.get('https://stellarburgers.education-services.ru/')
        password = generate_password()
        driver.find_element(*locators.ENTRANCE_ACCOUNT).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM)) 
        driver.find_element(*locators.EMAIL_INPUT).send_keys("anna_kiseleva_59_160@gmail.com")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*locators.ENTRANCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'

    #вход через кнопку «Личный кабинет»
    def test_entrance_account(self, driver):
        driver.get('https://stellarburgers.education-services.ru/')
        password = generate_password()
        driver.find_element(*locators.ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))   
        driver.find_element(*locators.EMAIL_INPUT).send_keys("anna_kiseleva_59_160@gmail.com")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*locators.ENTRANCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'

    #вход через кнопку в форме регистрации
    def test_entrance_registration(self, driver):
        driver.get('https://stellarburgers.education-services.ru/register')
        driver.find_element(*locators.NAME_INPUT).send_keys("Gogol")
        driver.find_element(*locators.EMAIL_INPUT).send_keys("gogolfatcat@gmail.com")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys('password')
        driver.find_element(*locators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        driver.find_element(*locators.EMAIL_INPUT).send_keys("gogolfatcat@gmail.com")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys('password')
        driver.find_element(*locators.ENTRANCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'
                             

    #вход через кнопку в форме восстановления пароля
    def test_entrance_re_password(self, driver):
        driver.get('https://stellarburgers.education-services.ru/login')
        driver.find_element(*locators.RE_PASSWORD).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.FORM_REPASSWORD)) 
        driver.find_element(*locators.EMAIL_INPUT).send_keys("anna_kiseleva_59_160@gmail.com")   
        driver.find_element(*locators.RECOVER).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.LOGIN_FORM))
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("gogolfatcat")
        driver.find_element(*locators.CODE_FROM_EMAIL).send_keys("12345")
        driver.find_element(*locators.SAVE_BUTTON).click()
        driver.find_element(*locators.EMAIL_INPUT).send_keys("anna_kiseleva_59_160@gmail.com")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("gogolfatcat")
        driver.find_element(*locators.ENTRANCE_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'
    