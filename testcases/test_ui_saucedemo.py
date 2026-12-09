from playwright.sync_api import Page, expect

def test_saucedemo_login_success(page: Page):
    page.goto("https://www.saucedemo.com/")
    print("\n[UI] Opened SauceDemo login page")

    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    print("[UI] Filled username and password")

    page.click("#login-button")
    print("[UI] Clicked login button")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    print("[UI] Login successful, redirected to inventory page")