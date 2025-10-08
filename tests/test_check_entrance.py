import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import Data
from locators import *

class TestLogin:
    
    def test_login_from_main_page(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        time.sleep(3)

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))

        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_login_personal_account_button(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        time.sleep(3)

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        time.sleep(3)

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))

        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_login_from_registration(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)

        driver.find_element(*REG_SUBMIT_LINK).click()
        time.sleep(3)

        driver.find_element(*REG_LOGIN_LINK).click()
        time.sleep(3)

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        time.sleep(3)

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))

        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_login_from_restore_password_form(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)

        driver.find_element(*LOGIN_RESTORE_LINK).click()
        time.sleep(3)

        driver.find_element(*REG_LOGIN_LINK).click()
        time.sleep(3)

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        time.sleep(3)

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))

        assert driver.current_url == Data.STELLAR_BURGERS_URL

