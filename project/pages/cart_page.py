from playwright.sync_api import Page
from pages.checkout_page import CheckoutPage

class CartPage:
    def __init__(self,page:Page):
        self.page = page

    def click_by_id(self, locator_name: str):
        self.page.locator(f"{locator_name}").click()

    def checkout_page_cls(self):
        return CheckoutPage(self.page)