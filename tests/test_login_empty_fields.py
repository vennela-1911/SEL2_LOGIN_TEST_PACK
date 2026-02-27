from src.pages.login_page import LoginPage

def test_login_empty_fields(driver):
    login = LoginPage(driver)
    login.login("", "")

    assert "login" in driver.current_url.lower()
    assert "your username is invalid!" in login.get_message().lower()