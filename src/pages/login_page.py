from selenium.webdriver.common.by import By
from src.utils.helpers import Helpers

class LoginPage(Helpers):

    # Correct Locators for Heroku Site
    username_input = (By.ID, "username")
    password_input = (By.ID, "password")
    login_button = (By.CSS_SELECTOR, "button[type='submit']")
    message_box = (By.ID, "flash")
    logout_button = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def login(self, username, password):
        self.type_text(self.username_input, username)
        self.type_text(self.password_input, password)
        self.click(self.login_button)

    def get_message(self):
        return self.get_text(self.message_box)

    def logout(self):
        self.click(self.logout_button)