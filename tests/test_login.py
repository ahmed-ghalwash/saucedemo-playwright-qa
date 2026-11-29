import pytest
from playwright.sync_api import expect

from pages.pages import BASE_URL


def test_valid_login_opens_inventory(login_page, page):
    login_page.login()
    page.wait_for_url("**/inventory.html")
    expect(page.locator(".inventory_item")).to_have_count(6)


def test_locked_out_user_sees_error(login_page):
    login_page.login("locked_out_user")
    expect(login_page.error).to_contain_text("locked out")


def test_wrong_password_shows_error(login_page):
    login_page.login("standard_user", "wrong")
    expect(login_page.error).to_contain_text("do not match")


@pytest.mark.parametrize("user,pw,msg", [
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_empty_fields_validation(login_page, user, pw, msg):
    login_page.login(user, pw)
    expect(login_page.error).to_contain_text(msg)


def test_inventory_requires_login(page):
    page.goto(f"{BASE_URL}/inventory.html")
    expect(page.locator("[data-test=error]")).to_contain_text("when you are logged in")


def test_logout_returns_to_login(inventory, page):
    inventory.logout()
    expect(page.locator("[data-test=login-button]")).to_be_visible()
