import pytest
from selenium import webdriver
from src.config.config import Config

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(Config.BASE_URL)
    driver.implicitly_wait(Config.IMPLICIT_WAIT)

    yield driver

    driver.quit()