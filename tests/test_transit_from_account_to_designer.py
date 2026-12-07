from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
import locators

class TestTransit:
    #переход по клику на «Конструктор»
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/account/profile')
    driver.find_element(*locators.CONSTRUCTOR_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "BurgerIngredients_ingredients__1N8v2")))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/'
    driver.quit()

    #переход по клику на логотип Stellar Burgers
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/account/profile')
    driver.find_element(*locators.SIGN).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "BurgerIngredients_ingredients__1N8v2")))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/'
    driver.quit()