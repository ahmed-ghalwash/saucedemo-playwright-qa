"""Exploratory checks against problem_user, an account the site ships with
intentional defects. Each test asserts the CORRECT behaviour, so a failing
test is a reproduced bug. They are marked xfail so the suite stays green
while the bugs stay documented. See docs/BUG_REPORTS.md."""
import pytest

known = pytest.mark.xfail(reason="reproduced defect, see docs/BUG_REPORTS.md", strict=True)


@known
def test_BUG001_product_images_are_unique(problem_inventory):
    srcs = problem_inventory.page.locator(".inventory_item_img img").evaluate_all("els => els.map(e => e.src)")
    assert len(set(srcs)) == len(srcs)


@known
def test_BUG002_remove_button_works_on_inventory(problem_inventory):
    problem_inventory.page.click("[data-test=add-to-cart-sauce-labs-backpack]")
    problem_inventory.page.click("[data-test=remove-sauce-labs-backpack]")
    assert problem_inventory.page.locator(".shopping_cart_badge").count() == 0


@known
def test_BUG003_last_name_field_keeps_input(problem_inventory):
    problem_inventory.page.click("[data-test=add-to-cart-sauce-labs-backpack]")
    problem_inventory.page.click(".shopping_cart_link")
    problem_inventory.page.click("[data-test=checkout]")
    problem_inventory.page.fill("[data-test=lastName]", "Ghalwash")
    assert problem_inventory.page.input_value("[data-test=lastName]") == "Ghalwash"


@known
def test_BUG004_sorting_changes_order(problem_inventory):
    before = problem_inventory.page.locator(".inventory_item_name").all_inner_texts()
    problem_inventory.page.select_option("[data-test=product-sort-container]", "za")
    after = problem_inventory.page.locator(".inventory_item_name").all_inner_texts()
    assert after == sorted(before, reverse=True)
