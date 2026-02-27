class Config:

    # Correct Working Demo Site
    BASE_URL = "https://the-internet.herokuapp.com/login"

    # Browser
    BROWSER = "chrome"

    # Waits
    IMPLICIT_WAIT = 5
    EXPLICIT_WAIT = 10

    # Valid Credentials
    VALID_USERNAME = "tomsmith"
    VALID_PASSWORD = "SuperSecretPassword!"

    # Invalid Credentials
    INVALID_USERNAME = "wronguser"
    INVALID_PASSWORD = "wrongpass"

    # Screenshot Folder
    SCREENSHOT_PATH = "reports/screenshots"