from playwright.sync_api import expect

BACKPACK = "sauce-labs-backpack"
BIKE = "sauce-labs-bike-light"


def test_sort_price_low_to_high(inventory):
    inventory.sort_by("lohi")
    prices = inventory.prices()
    assert prices == sorted(prices)


def test_sort_name_z_to_a(inventory):
    inventory.sort_by("za")
    names = inventory.names()
    assert names == sorted(names, reverse=True)


def test_add_to_cart_updates_badge(inventory):
    inventory.add(BACKPACK)
    expect(inventory.badge).to_have_text("1")
    inventory.add(BIKE)
    expect(inventory.badge).to_have_text("2")


def test_remove_from_cart_clears_badge(inventory):
    inventory.add(BACKPACK)
    inventory.remove(BACKPACK)
    expect(inventory.badge).to_have_count(0)


def test_cart_lists_added_item(inventory, page):
    inventory.add("sauce-labs-onesie")
    inventory.open_cart()
    expect(page.locator(".inventory_item_name")).to_have_text(["Sauce Labs Onesie"])


def test_product_details_page(inventory, page):
    page.click("text=Sauce Labs Backpack")
    expect(page.locator(".inventory_details_name")).to_have_text("Sauce Labs Backpack")
    expect(page.locator("[data-test=inventory-item-price]")).to_have_text("$29.99")
