from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_products_page(driver):
    driver.get("https://www.saucedemo.com/")

    # Login
    login_page = LoginPage(driver)
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    # Verify products page
    products_page = ProductsPage(driver)

    assert products_page.get_page_title() == "Products"
    assert products_page.get_product_count() == 6