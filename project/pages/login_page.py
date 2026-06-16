from playwright.sync_api import Page, expect
from pages.home_page import HomePage

class LoginPage:
    def __init__(self, page:Page):
        self.page = page

    def navigate(self):
        self.page.goto("https://www.saucedemo.com/")

    def fill_input(self, locator_name:str, input_val:str):
        self.page.locator(f"{locator_name}").fill(input_val)

    def click_btn(self, btn_name:str):
        self.page.get_by_role("button", name=btn_name).click()

    def search_for_text(self, given_txt:str):
        expect(self.page.get_by_text(given_txt)).to_be_visible()

    def home_page_cls(self):
        return HomePage(self.page)