"""Page objects for saucedemo.com. Selectors live here, tests stay readable."""
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com"


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(BASE_URL)
        return self

    def login(self, user="standard_user", password="secret_sauce"):
        self.page.fill("[data-test=username]", user)
        self.page.fill("[data-test=password]", password)
        self.page.click("[data-test=login-button]")

    @property
    def error(self):
        return self.page.locator("[data-test=error]")


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page

    @property
    def items(self):
        return self.page.locator(".inventory_item")

    def names(self):
        return self.page.locator(".inventory_item_name").all_inner_texts()

    def prices(self):
        texts = self.page.locator(".inventory_item_price").all_inner_texts()
        return [float(t.replace("$", "")) for t in texts]

    def sort_by(self, value):
        self.page.select_option("[data-test=product-sort-container]", value)

    def add(self, slug):
        self.page.click(f"[data-test=add-to-cart-{slug}]")

    def remove(self, slug):
        self.page.click(f"[data-test=remove-{slug}]")

    @property
    def badge(self):
        return self.page.locator(".shopping_cart_badge")

    def open_cart(self):
        self.page.click(".shopping_cart_link")

    def logout(self):
        self.page.click("#react-burger-menu-btn")
        self.page.click("#logout_sidebar_link")


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page

    def start(self):
        self.page.click("[data-test=checkout]")

    def fill_info(self, first="Test", last="User", zip_="12345"):
        self.page.fill("[data-test=firstName]", first)
        self.page.fill("[data-test=lastName]", last)
        self.page.fill("[data-test=postalCode]", zip_)
        self.page.click("[data-test=continue]")

    @property
    def error(self):
        return self.page.locator("[data-test=error]")
