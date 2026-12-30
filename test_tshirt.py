from playwright.sync_api import sync_playwright

def test_add_bolt_tshirt():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # 1. Log in first (required to reach the shopping items page)
        page.goto("https://saucedemo.com")
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")
        
        # 2. PASTE YOUR LINE HERE (clicks the Bolt T-Shirt button)
        page.click("#add-to-cart-sauce-labs-bolt-t-shirt")
        
        # 3. Verify it worked and save a screenshot
        cart_count = page.inner_text(".shopping_cart_badge")
        print(f"\nCart count is now: {cart_count}")
        page.screenshot(path="tshirt_added.png")
        
        assert cart_count == "1"
        browser.close()
