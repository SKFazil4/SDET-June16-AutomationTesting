from playwright.sync_api import Page, expect
import random
from pages.cart_page import CartPage

class HomePage:
    def __init__(self, page:Page):
        self.page = page

    def click_by_id(self, locator_name:str):
        self.page.locator(f"{locator_name}").click()

    def add_items_to_cart(self, count:int = 2):
        items = self.page.locator('[data-test="inventory-item-description"]')
        total = items.count()

        random_indices = random.sample(range(total), count)

        for i in random_indices:
            item = items.nth(i)
            item.locator('button[data-test^="add-to-cart"]').click()

    def item_not_visible_check(self):
        expect(self.page.locator("#shopping-cart-badge")).to_have_count(0)

    def select_filter(self, option_name:str):
        self.page.locator('[data-test="product-sort-container"]').select_option(label=option_name)

    def check_items_order(self, order_type:str):
        items = self.page.locator('[data-test="inventory-item-description"]')
        total = items.count()
        items_values = []

        for i in range(total):
            item = items.nth(i)
            item_price = item.locator('[data-test="inventory-item-price"]').inner_text()
            price = float(item_price.split("$")[1])
            items_values.append(price)

        if order_type == "ascending":
            assert items_values == sorted(items_values)
        elif order_type == "descending":
            assert items_values == sorted(items_values, reverse=True)

    def cart_page_cls(self):
        return CartPage(self.page)