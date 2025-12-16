from pages.login_page import LoginPage

def test_login_failure(driver):
    login = LoginPage(driver)
    login.login("locked_out_user", "secret_sauce")

    assert login.is_error_displayed()
