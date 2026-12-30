from playwright.sync_api import sync_playwright

def test_google_title():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://google.com")
        
        # 1. Print text output to the terminal
        title = page.title()
        print(f"\nPage Title is: {title}")
        print(f"Current URL is: {page.url}")
        
        # 2. Save a visual screenshot of the page
        page.screenshot(path="google_page.png")
        
        assert "Google" in title
        browser.close()
