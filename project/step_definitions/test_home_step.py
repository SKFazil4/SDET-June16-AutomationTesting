from pytest_bdd import given, when, then, scenarios, parsers
from pages.login_page import LoginPage
from utils.login_details import *

scenarios("../features/home_feature.feature")

@given("the user logs into the application")
def given_user_log_into_application(login_page_fix:LoginPage, context:dict):
    login_page_fix.navigate()
    login_page_fix.fill_input("#user-name", CORRECT_USERNAME)
    login_page_fix.fill_input("#password", CORRECT_PASSWORD)
    login_page_fix.click_btn("Login")
    login_page_fix.search_for_text("Products")
    context["home_page"] = login_page_fix.home_page_cls()

@when("the user adds the items into cart")
def when_user_adds_items_into_cart(context:dict):
    home_page = context["home_page"]
    home_page.add_items_to_cart()

@when("the user click on the reset button")
def when_user_click_on_reset_button(context:dict):
    home_page = context["home_page"]
    home_page.click_by_id("#react-burger-menu-btn")
    home_page.click_by_id("#reset_sidebar_link")
    home_page.click_by_id("#react-burger-cross-btn")

@when(parsers.parse('the user selects "{filter_option}" option'))
def when_user_selects_filter_option(context:dict, filter_option:str):
    home_page = context["home_page"]
    home_page.select_filter(filter_option)

@when("the user goes into cart")
def when_user_clicks_cart(context:dict):
    home_page = context["home_page"]
    home_page.click_by_id('[data-test="shopping-cart-link"]')

    cart_page = home_page.cart_page_cls()
    context["cart_page"] = cart_page

@when("the user selects checkout")
def when_user_selects_checkout(context:dict):
    cart_page = context["cart_page"]
    context["checkout_page"] = cart_page.checkout_page_cls()

    cart_page.click_by_id("#checkout")

@when("user fills details")
def when_user_fills_details(context:dict):
    checkout_page = context["checkout_page"]

    checkout_page.fill_the_input("#first-name","John")
    checkout_page.fill_the_input("#last-name", "Doe")
    checkout_page.fill_the_input("#postal-code", "533005")

    checkout_page.click_by_id("#continue")


@when("user clicks finish")
def when_user_clicks_finish(context:dict):
    checkout_page = context["checkout_page"]

    checkout_page.click_by_id("#finish")

@then("the checkout complete page should be visible")
def then_check_complete_page(context:dict):
    checkout_page = context["checkout_page"]

    checkout_page.look_for_txt("Thank you for your order!")

@then("the cart value should be empty")
def then_check_cart_value(context:dict):
    home_page = context["home_page"]
    home_page.item_not_visible_check()

@then(parsers.parse('the items should be sorted in {order}'))
def then_check_items_orders(context:dict, order:str):
    home_page = context["home_page"]
    home_page.check_items_order(order)