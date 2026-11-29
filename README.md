# saucedemo-playwright-qa

[![tests](https://github.com/ahmed-ghalwash/saucedemo-playwright-qa/actions/workflows/tests.yml/badge.svg)](https://github.com/ahmed-ghalwash/saucedemo-playwright-qa/actions/workflows/tests.yml)

End-to-end tests for [Swag Labs](https://www.saucedemo.com), a public demo shop made for practising test automation. Written in Python with Playwright and pytest.

## What's tested

- **Login**: valid login, locked-out user, wrong password, empty fields, opening a page without logging in, logout
- **Inventory and cart**: sorting, adding and removing items, cart badge, cart contents, product page
- **Checkout**: full purchase with the item total checked, required-field errors
- **Bugs**: the site has a `problem_user` account with built-in defects. Four of them are reproduced in `tests/test_problem_user.py` and written up in [docs/BUG_REPORTS.md](docs/BUG_REPORTS.md)

Those four tests assert what the site *should* do, and are marked `xfail(strict=True)`. They fail today, which is expected. If the site ever fixes one, the run goes red so the test gets updated.

![problem_user sees one image for every product](docs/screenshots/1-bug001-same-image-for-all-products.png)

## Layout

```
pages/        page objects (selectors live here)
tests/        test files and fixtures
docs/         bug reports and screenshots
.github/      CI workflow
```

## Running it

Python 3.10 or newer.

```
pip install -r requirements.txt
playwright install chromium
pytest
```

Last local run: 16 passed, 4 xfailed.

CI runs the same thing on every push and attaches an HTML report to the run.

## Notes

The tests hit the live demo site, so a slow network can cause a flaky failure. I used Playwright's built-in waiting (`expect(...)`) instead of fixed sleeps to keep that down. Everything runs against a shared public site, so no real data is involved.
