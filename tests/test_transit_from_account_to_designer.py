from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/account/profile')
driver.find_element(By.XPATH,"//*[normalize-space()='Конструктор']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "BurgerIngredients_ingredients__1N8v2")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/'
driver.quit()

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/account/profile')
driver.find_element(By.XPATH, "//a[@href='/']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "BurgerIngredients_ingredients__1N8v2")))
assert driver.current_url == 'https://stellarburgers.education-services.ru/'
driver.quit()