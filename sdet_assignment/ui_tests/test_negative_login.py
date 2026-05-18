from playwright.sync_api import sync_playwright


def test_invalid_login():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "wrong_user")
        page.fill("#password", "wrong_password")

        page.click("#login-button")

        error = page.locator("[data-test='error']")

        assert error.is_visible()

        browser.close()
