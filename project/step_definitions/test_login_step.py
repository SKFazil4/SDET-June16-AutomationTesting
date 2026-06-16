from pytest_bdd import scenarios, given, when, then, parsers
from pages.login_page import LoginPage
from utils.login_details import *

scenarios("../features/login_feature.feature")

@given("the user navigate to the Login Page")
def given_user_navigates(login_page_fix:LoginPage):
    login_page_fix.navigate()

@when(parsers.parse('the user logs in with "{username}"'))
def when_user_enters_details(login_page_fix:LoginPage, username:str):
    login_page_fix.fill_input("#user-name", username)
    login_page_fix.fill_input("#password", CORRECT_PASSWORD)

@when("the user clicks on submit")
def when_user_submits(login_page_fix:LoginPage):
    login_page_fix.click_btn("Login")

@then(parsers.parse('the user should see "{expected}"'))
def then_user_should_navigate(login_page_fix:LoginPage, expected:str):
    login_page_fix.search_for_text(expected)