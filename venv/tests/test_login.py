from config.config import BASE_URL
from pages.login_page import LoginPage
from utils.logger import logger


def test_login(page):

    logger.info("Test Started")

    page.goto(BASE_URL)

    logger.info("Navigated to Application")

    login = LoginPage(page)

    login.login(
        "standard_user",
        "secret_sauce"
    )

    logger.info("Login Completed")

    assert "inventory" in page.url

    logger.info("Test Passed")