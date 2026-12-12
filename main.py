from playwright.sync_api import sync_playwright, expect

url = "https://food.grab.com/ph/en/restaurants?search=jollibee"

def main() -> None:
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False, slow_mo=100)
        context = browser.new_context(
            locale="en-PH",
            timezone_id="Asia/Manila",
            geolocation={"latitude": 6.91028, "longitude": 122.07389},
            permissions=["geolocation"])
        
        page = context.new_page()
        page.goto(url, wait_until="domcontentloaded")
        page.wait_for_timeout(3000)
        print(page.url)
        print(page.title())
        
        context.close()
        browser.close()

if __name__ == "__main__":
    main()