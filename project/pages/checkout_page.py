from playwright.sync_api import Page, expect

class CheckoutPage:
    def __init__(self,page:Page):
        self.page = page

    def fill_the_input(self, locator_name:str, input_val:str):
        self.page.locator(locator_name).fill(input_val)

    def click_by_id(self, locator_name: str):
        self.page.locator(f"{locator_name}").click()

    def look_for_txt(self, given_text:str):
        self.page.wait_for_timeout(3000)
        expect(self.page.get_by_text(given_text)).to_be_visible()