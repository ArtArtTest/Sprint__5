import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import Data
from locators import *

class TestPersonalAcc:

    def test_navigate_to_personal_acc(self,driver):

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
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        time.sleep(3)

        WebDriverWait(driver,10).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        

    
    def test_navigate_to_personal_acc_and_to_main_by_logo(self,driver):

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
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        time.sleep(3)
        
        driver.find_element(*HEAD_LOGO).click()
        time.sleep(3)

        WebDriverWait(driver,10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_navigate_to_personal_acc_and_to_main_by_conctructor(self,driver):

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
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        time.sleep(3)
        
        driver.find_element(*CONSTRUCTION_LINK).click()
        time.sleep(3)

        WebDriverWait(driver,10).until(EC.visibility_of_element_located(ORDER_BUTTON))
        assert driver.current_url == Data.STELLAR_BURGERS_URL

    def test_logout_from_personal_acc(self,driver):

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
        
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        time.sleep(3)
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        
        driver.find_element(*LOGOUT_BUTTON).click()
        time.sleep(3)

        WebDriverWait(driver,10).until(EC.visibility_of_element_located(LOGIN_SUBMIT_BUTTON))
        assert driver.current_url == Data.STELLAR_BURGERS_LOGIN


    