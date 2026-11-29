import pytest
from playwright.sync_api import sync_playwright

from pages.pages import CheckoutPage, InventoryPage, LoginPage


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.fixture
def page(browser):
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    pg = ctx.new_page()
    yield pg
    ctx.close()


@pytest.fixture
def login_page(page):
    return LoginPage(page).open()


def _logged_in(page, user):
    lp = LoginPage(page).open()
    lp.login(user)
    page.wait_for_url("**/inventory.html")
    return InventoryPage(page)


@pytest.fixture
def inventory(page):
    return _logged_in(page, "standard_user")


@pytest.fixture
def problem_inventory(page):
    return _logged_in(page, "problem_user")


@pytest.fixture
def checkout(page):
    return CheckoutPage(page)
