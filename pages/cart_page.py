from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    CART_TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTON = (By.ID, "remove-sauce-labs-backpack")

    # Actions
    def get_cart_title(self):
        element = self.wait.until(
            EC.visibility_of_element_located(self.CART_TITLE)
        )
        return element.text

    def get_product_name(self):
        element = self.wait.until(
            EC.visibility_of_element_located(self.PRODUCT_NAME)
        )
        return element.text

    def remove_backpack(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.REMOVE_BUTTON)
        )
        button.click()

    def get_cart_item_count(self):
        items = self.driver.find_elements(*self.CART_ITEMS)
        return len(items)