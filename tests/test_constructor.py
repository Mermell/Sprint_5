from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait 
import locators as locators 
import time
from links import main

class TestConstructor:
    #Переход к разделу "Булки"
    def test_tab_bread_section(self, driver):
        driver.get(main())
        wait = WebDriverWait(driver, 20)
        tab_sauce = wait.until(expected_conditions.element_to_be_clickable(locators.SAUCE))
        tab_sauce.click()
        time.sleep(5)
        wait = WebDriverWait(driver, 20)
        tab_bread = wait.until(expected_conditions.element_to_be_clickable(locators.BREAD))
        tab_bread.click()
        time.sleep(5)
        bread_card = wait.until(expected_conditions.visibility_of_element_located(locators.BREAD_CARD))
        assert bread_card.is_displayed()
    

    #Переход к разделу "Соусы"
    def test_tab_sauce_section(self, driver):
        driver.get(main())
        wait = WebDriverWait(driver, 20)
        tab_sauce = wait.until(expected_conditions.element_to_be_clickable(locators.SAUCE))
        tab_sauce.click()
        time.sleep(5)
        sauce_card = wait.until(expected_conditions.visibility_of_element_located(locators.SAUCE_CARD))
        assert sauce_card.is_displayed()

    #Переход к разделу "Начинки"
    def test_tab_fillings_section(self, driver):
        driver.get(main())
        wait = WebDriverWait(driver, 20)
        tab_filling = wait.until(expected_conditions.element_to_be_clickable(locators.FILLING))
        tab_filling.click()
        time.sleep(5)
        filling_card = wait.until(expected_conditions.visibility_of_element_located(locators.FILLING_CARD))
        assert filling_card.is_displayed()  