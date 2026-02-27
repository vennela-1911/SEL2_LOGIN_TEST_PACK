from src.pages.login_page import LoginPage
from src.config.config import Config

def test_login_invalid_password(driver):
    login = LoginPage(driver)
    login.login(Config.VALID_USERNAME, Config.INVALID_PASSWORD)

    assert "login" in driver.current_url.lower()
    assert "your password is invalid!" in login.get_message().lower()