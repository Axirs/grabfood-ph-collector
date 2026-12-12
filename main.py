from playwright.sync_api import sync_playwright

url = "https://food.grab.com/ph/en//"

def main() -> None:
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False, slow_mo=1000)
        page = browser.new_page()
        page.goto(url, wait_until="domcontentloaded")
        print(page.title())
        browser.close()
if __name__ == "__main__":
    main()