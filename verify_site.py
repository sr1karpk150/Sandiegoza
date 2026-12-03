from pathlib import Path
from playwright.sync_api import sync_playwright

url = Path('index.html').resolve().as_uri()
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    for width, height, label in [(1440, 900, 'desktop'), (390, 844, 'mobile')]:
        page = browser.new_page(viewport={'width': width, 'height': height}, device_scale_factor=1)
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url, wait_until='domcontentloaded')
        page.wait_for_timeout(900)
        page.screenshot(path=f'{label}.png', full_page=True)
        print(label, 'title=', page.title(), 'horizontal_overflow=', page.evaluate('document.documentElement.scrollWidth > innerWidth'), 'errors=', errors)
        page.get_by_role('tab', name='Map').click()
        page.wait_for_timeout(500)
        print(label, 'map_visible=', page.locator('#panel-map').is_visible(), 'map_status=', page.locator('#map-status').inner_text())
        page.get_by_role('tab', name='Dining').click()
        print(label, 'dining_visible=', page.locator('#panel-dining').is_visible())
        page.close()
    browser.close()
