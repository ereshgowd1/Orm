from pages.base_page import BasePage
from locators.login_locator import LoginLocator
from utils.logger import logger


class LoginPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

    def login(self, username, password):

        logger.info("Entering Username")

        self.fill(LoginLocator.USERNAME, username)

        logger.info("Entering Password")

        self.fill(LoginLocator.PASSWORD, password)

        logger.info("Clicking Login Button")

        self.click(LoginLocator.LOGIN_BUTTON)