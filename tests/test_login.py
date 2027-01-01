from pages.login_page import LoginPage


def test_valid_login(driver):
    driver.get("https://www.saucedemo.com/")

    login_page = LoginPage(driver)

    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    assert "/inventory.html" in driver.current_url


def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com/")

    login_page = LoginPage(driver)

    login_page.enter_username("standard_user")
    login_page.enter_password("wrong_password")
    login_page.click_login()

    error_message = login_page.get_error_message()

    assert "Username and password do not match" in error_message