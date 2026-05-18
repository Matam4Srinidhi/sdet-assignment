from playwright.sync_api import sync_playwright


def test_add_to_cart():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")

        page.click("#login-button")

        page.click("text=Add to cart")

        cart_badge = page.locator(".shopping_cart_badge")

        assert cart_badge.inner_text() == "1"

        browser.close()
