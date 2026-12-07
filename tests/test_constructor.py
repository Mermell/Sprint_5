from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By 
import locators 

class TestConstructor:
    #Переход к разделу "Булки"
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/')
    driver.find_element(*locators.BREAD).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.XPATH, "//span[normalize-space()='Булки']")))
    element = driver.find_element(*locators.BREAD_CARD)
    assert element()
    driver.quit()

    #Переход к разделу "Соусы"
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/')
    driver.find_element(*locators.SAUCE).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.XPATH, "//span[normalize-space()='Соусы']")))
    element = driver.find_element(*locators.SOUCE_CARD)
    assert element()
    driver.quit()

    #Переход к разделу "Начинки"
    driver = webdriver.Chrome()
    driver.get('https://stellarburgers.education-services.ru/')
    driver.find_element(*locators.FILLING).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.XPATH, "//span[normalize-space()='Начинки']")))
    element = driver.find_element(*locators.FILLING_CARD)
    assert element()
    driver.quit()   