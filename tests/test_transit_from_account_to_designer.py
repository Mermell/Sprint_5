from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import locators as locators
from links import profile

class TestTransit:
    #переход по клику на «Конструктор»
    def test_transit_constructor(self, driver):
        driver.get(profile())
        wait = WebDriverWait(driver, 20)
        constructor_click = wait.until(expected_conditions.element_to_be_clickable(locators.CONSTRUCTOR_BUTTON))
        constructor_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'


    #переход по клику на логотип Stellar Burgers
    def test_transit_sign(self, driver):
        driver.get(profile())
        wait = WebDriverWait(driver, 20)
        logo_click = wait.until(expected_conditions.element_to_be_clickable(locators.LOGO))
        logo_click.click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(locators.CONSTRUCTOR_SECTION))
        assert driver.current_url == 'https://stellarburgers.education-services.ru/'