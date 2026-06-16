import pytest
from playwright.sync_api import Playwright, Page
from pages.login_page import LoginPage

@pytest.fixture
def page(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    yield page
    page.close()
    context.close()

@pytest.fixture
def login_page_fix(page:Page):
    yield LoginPage(page)

@pytest.fixture
def context():
    return {}
