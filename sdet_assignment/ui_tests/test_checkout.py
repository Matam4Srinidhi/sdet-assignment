from playwright.sync_api import sync_playwright


def test_checkout():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")

        page.click("#login-button")

        page.click("text=Add to cart")

        page.click(".shopping_cart_link")

        page.click("#checkout")

        page.fill("#first-name", "John")
        page.fill("#last-name", "Doe")
        page.fill("#postal-code", "500001")

        page.click("#continue")

        page.click("#finish")

        success = page.locator(".complete-header")

        assert success.inner_text() == "Thank you for your order!"

        browser.close()
