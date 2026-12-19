from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.magicbricks.com/property-for-sale/residential-real-estate?proptype=Multistorey-Apartment,Builder-Floor-Apartment,Penthouse,Studio-Apartment,Residential-House,Villa,Residential-Land&cityName=Delhi&locality=Connaught-Place")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="screenshot.png")
    print(page.title())
    browser.close()