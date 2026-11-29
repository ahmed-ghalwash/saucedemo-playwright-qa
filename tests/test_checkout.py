from playwright.sync_api import expect


def to_checkout(inventory, checkout):
    inventory.add("sauce-labs-backpack")
    inventory.add("sauce-labs-bike-light")
    inventory.open_cart()
    checkout.start()


def test_full_checkout_happy_path(inventory, checkout, page):
    to_checkout(inventory, checkout)
    checkout.fill_info()
    expect(page.locator("[data-test=subtotal-label]")).to_have_text("Item total: $39.98")
    page.click("[data-test=finish]")
    expect(page.locator("[data-test=complete-header]")).to_contain_text("Thank you for your order")


def test_checkout_requires_first_name(inventory, checkout):
    to_checkout(inventory, checkout)
    checkout.fill_info(first="")
    expect(checkout.error).to_contain_text("First Name is required")


def test_checkout_requires_zip(inventory, checkout):
    to_checkout(inventory, checkout)
    checkout.fill_info(zip_="")
    expect(checkout.error).to_contain_text("Postal Code is required")
