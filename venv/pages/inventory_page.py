from pages.base_page import BasePage
from locators.inventory_locator import InventoryLocator


class InventoryPage(BasePage):

    def add_product(self):

        self.click(InventoryLocator.ADD_TO_CART)

    def open_cart(self):

        self.click(InventoryLocator.SHOPPING_CART)

    def get_page_title(self):

        return self.get_text(InventoryLocator.TITLE)