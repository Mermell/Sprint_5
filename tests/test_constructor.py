from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By 

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/')
driver.find_element(By.XPATH,"//span[@class='text text_type_main-default'][contains(text(), 'Булки')]").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.XPATH, "//span[normalize-space()='Булки']")))
element = driver.find_element(By.XPATH, "//a[@href='/ingredient/6ae327a87e8698001b542b38']")
assert 'Краторная булка N-200i' in element.text
driver.quit()

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/')
driver.find_element(By.XPATH,"//span[@class='text text_type_main-default' and normalize-space()='Соусы']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.XPATH, "//span[normalize-space()='Соусы']")))
element = driver.find_element(By.XPATH, "//a[@href='/ingredient/6ae327a87e8698001b542b3f']")
assert 'Соус фирменный Space Sauce' in element.text
driver.quit()

driver = webdriver.Chrome()
driver.get('https://stellarburgers.education-services.ru/')
driver.find_element(By.XPATH,"//span[@class='text text_type_main-default' and normalize-space()='Начинки']").click()
WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.XPATH, "//span[normalize-space()='Начинки']")))
element = driver.find_element(By.XPATH, "//a[@href='/ingredient/6ae327a87e8698001b542b42']")
assert 'Хрустящие минеральные кольца' in element.text 
driver.quit()   