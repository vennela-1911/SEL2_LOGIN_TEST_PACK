from src.pages.login_page import LoginPage
from src.config.config import Config

def test_login_invalid_username(driver):
    login = LoginPage(driver)
    login.login(Config.INVALID_USERNAME, Config.VALID_PASSWORD)

    assert "login" in driver.current_url.lower()
    assert "your username is invalid!" in login.get_message().lower()