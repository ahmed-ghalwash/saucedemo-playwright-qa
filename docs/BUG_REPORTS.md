# Bug reports

Found while testing https://www.saucedemo.com with the `problem_user` account (password `secret_sauce`). This is a public practice site that ships with intentional defects. Each one is reproduced by an automated test that fails while the bug exists (`tests/test_problem_user.py`).

Environment: Chromium (Playwright), desktop 1280x800, tested 29 Nov 2026.

---

## BUG-001: Every product shows the same placeholder image
- **Severity:** Medium (looks broken, users cannot tell products apart)
- **Steps:** 1. Log in as `problem_user`. 2. Look at the product list.
- **Expected:** Each of the 6 products shows its own picture.
- **Actual:** All 6 products show the same image (`sl-404...jpg`).
- **Evidence:** `docs/screenshots/1-bug001-same-image-for-all-products.png`
- **Test:** `test_BUG001_product_images_are_unique`

## BUG-002: "Remove" button does nothing on the product list
- **Severity:** High (cart state cannot be changed from the list page)
- **Steps:** 1. Log in as `problem_user`. 2. Click "Add to cart" on Sauce Labs Backpack. 3. Click "Remove" on the same item.
- **Expected:** The item leaves the cart and the cart badge disappears.
- **Actual:** The cart badge still shows 1.
- **Evidence:** `docs/screenshots/2-bug002-remove-button-does-nothing.png`
- **Test:** `test_BUG002_remove_button_works_on_inventory`

## BUG-003: Last Name field in checkout loses what you type
- **Severity:** High (blocks checkout)
- **Steps:** 1. Log in as `problem_user`. 2. Add any item, open the cart, click Checkout. 3. Type a last name.
- **Expected:** The field keeps the text.
- **Actual:** The field stays empty.
- **Test:** `test_BUG003_last_name_field_keeps_input`

## BUG-004: Sorting does not sort
- **Severity:** Medium
- **Steps:** 1. Log in as `problem_user`. 2. Choose "Name (Z to A)" in the sort menu.
- **Expected:** Products are ordered Z to A.
- **Actual:** The order is not Z to A (first item stays "Sauce Labs Backpack"; the sort works for `standard_user`, see `test_sort_name_z_to_a`).
- **Test:** `test_BUG004_sorting_changes_order`
