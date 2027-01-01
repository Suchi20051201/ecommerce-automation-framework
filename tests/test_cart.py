from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def test_add_and_remove_product_from_cart(driver):

    driver.get("https://www.saucedemo.com/")

    # Step 1: Login
    login_page = LoginPage(driver)
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    # Step 2: Add backpack to cart
    products_page = ProductsPage(driver)
    products_page.add_backpack_to_cart()

    assert products_page.get_cart_count() == "1"

    # Step 3: Open shopping cart
    products_page.open_cart()

    # Step 4: Verify cart contents
    cart_page = CartPage(driver)

    assert cart_page.get_cart_title() == "Your Cart"
    assert cart_page.get_product_name() == "Sauce Labs Backpack"
    assert cart_page.get_cart_item_count() == 1

    # Step 5: Remove backpack
    cart_page.remove_backpack()

    # Step 6: Verify cart is empty
    assert cart_page.get_cart_item_count() == 0