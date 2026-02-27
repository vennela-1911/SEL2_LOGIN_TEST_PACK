from src.pages.login_page import LoginPage
from src.config.config import Config

def test_login_valid(driver):
    login = LoginPage(driver)
    login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

    assert "secure" in driver.current_url.lower()
    assert "you logged into a secure area!" in login.get_message().lower()