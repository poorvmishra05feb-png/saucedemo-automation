from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.add_to_cart_btn = (
            By.XPATH,
            "//div[text()='Sauce Labs Backpack']/ancestor::div[@class='inventory_item']//button"
        )

        self.cart_badge = (
            By.XPATH,
            "//span[@class='shopping_cart_badge']"
        )

    def add_item_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.add_to_cart_btn)
        ).click()

    def get_cart_count(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.cart_badge)
        ).text
