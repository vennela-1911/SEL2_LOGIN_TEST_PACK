from src.pages.login_page import LoginPage
from src.config.config import Config

def test_logout(driver):
    login = LoginPage(driver)
    login.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)

    assert "secure" in driver.current_url.lower()

    login.logout()

    assert "login" in driver.current_url.lower()
    assert "you logged out of the secure area!" in login.get_message().lower()