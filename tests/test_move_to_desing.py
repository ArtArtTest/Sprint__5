import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import Data
from locators import *

class TestDesing:

    def test_buns_in_constructor(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)

        driver.find_element(*SAUCES_TAB).click()
        time.sleep(3)

        driver.find_element(*BUNS_TAB).click()
        time.sleep(3)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2[text()='Булки']")))

    def test_sausec_in_constructor(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)

        driver.find_element(*SAUCES_TAB).click()
        time.sleep(3)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2[text()='Соусы']")))


        
    def test_fillings_in_constructor(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)

        driver.find_element(*FILLINGS_TAB).click()
        time.sleep(3)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.XPATH, "//h2[text()='Начинки']")))


