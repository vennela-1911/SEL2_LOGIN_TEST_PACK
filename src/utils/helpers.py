import os
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.config.config import Config

class Helpers:

    def __init__(self, driver):
        self.driver = driver

    def click(self, locator):
        self.wait_for_element(locator)
        self.driver.find_element(*locator).click()

    def type_text(self, locator, text):
        self.wait_for_element(locator)
        element = self.driver.find_element(*locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        self.wait_for_element(locator)
        return self.driver.find_element(*locator).text

    def wait_for_element(self, locator):
        WebDriverWait(self.driver, Config.EXPLICIT_WAIT).until(
            EC.visibility_of_element_located(locator)
        )

    def take_screenshot(self):
        if not os.path.exists(Config.SCREENSHOT_PATH):
            os.makedirs(Config.SCREENSHOT_PATH)

        file_name = f"{Config.SCREENSHOT_PATH}/error_{int(time.time())}.png"
        self.driver.save_screenshot(file_name)