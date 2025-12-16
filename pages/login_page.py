from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.username = (By.XPATH, "//input[@id='user-name']")
        self.password = (By.XPATH, "//input[@id='password']")
        self.login_btn = (By.XPATH, "//input[@id='login-button']")
        self.error_msg = (By.XPATH, "//h3[@data-test='error']")

    def login(self, user, pwd):
        self.wait.until(
            EC.visibility_of_element_located(self.username)
        ).send_keys(user)

        self.driver.find_element(*self.password).send_keys(pwd)
        self.driver.find_element(*self.login_btn).click()

    def is_error_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.error_msg)
        ).is_displayed()
