import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import Data
from locators import *
from generation_ep import generate_email 

class TestRegistration:
    def test_successful_registration(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        time.sleep(3)
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.VALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*REG_SUBMIT_BUTTON).click()
        time.sleep(3)

        driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(Data.VALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*LOGIN_SUBMIT_BUTTON).click()
        time.sleep(3)

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ORDER_BUTTON))

        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_registration_with_existing_email_fails(self, driver):
        
        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        time.sleep(3)
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(Data.EMAIL)
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.ANOTHER_PASSWORD)
        time.sleep(3)

        driver.find_element(*REG_SUBMIT_BUTTON).click()
        time.sleep(3)

        error_elements = driver.find_elements(*ERROR_MESSAGE)
        assert len(error_elements) > 0 

    def test_registration_without_email_fails(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        time.sleep(3)
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.VALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*REG_SUBMIT_BUTTON).click()
        time.sleep(3)

        assert driver.current_url != Data.STELLAR_BURGERS_LOGIN

    def test_registration_without_password_fails(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        time.sleep(3)
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(generate_email())
        time.sleep(3)

        driver.find_element(*REG_SUBMIT_BUTTON).click()
        time.sleep(3)

        assert driver.current_url != Data.STELLAR_BURGERS_LOGIN

    def test_registration_with_invalid_password_fails(self, driver):

        driver.get(Data.STELLAR_BURGERS_URL)
        time.sleep(3)
        
        driver.find_element(*MAIN_LOGIN_BUTTON).click()
        time.sleep(3)
        
        driver.find_element(*REG_SUBMIT_LINK).click()
        time.sleep(3)
        
        driver.find_element(*REG_NAME_INPUT).send_keys(Data.NAME)
        driver.find_element(*REG_EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*REG_PASSWORD_INPIT).send_keys(Data.INVALID_PASSWORD)
        time.sleep(3)

        driver.find_element(*REG_SUBMIT_BUTTON).click()
        time.sleep(3)

        error_elements = driver.find_elements(*ERROR_MESSAGE)
        assert len(error_elements) > 0 

