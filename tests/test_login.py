from source_page.login_page import LoginPage
import pytest


@pytest.mark.parametrize("username, password, expected", [("standard_user", "secret_sauce", "success"),
                                                          ("locked_out_user", "secret_sauce", "locked"),
                                                          ("invalid_user", "wrong_pass", "fail")])
def test_login(driver, username, password, expected):
    login = LoginPage(driver)
    login.open()
    login.login(username, password)

    if expected == "success":
        assert "inventory" in driver.current_url, "Login is failed"

    if expected == "locked":
        error = login.get_error_msg()
        assert "locked out" in error, f"wrong message {error}"

    if expected == "fail":
        error = login.get_error_msg()
        assert "do not match" in error, f"wrong message {error}"
