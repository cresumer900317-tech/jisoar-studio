import json, sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
html = (here/'render.html').read_text(encoding='utf-8').replace('__LAYOUT__', (here/'layout.json').read_text(encoding='utf-8'))
(here/'built.html').write_text(html, encoding='utf-8')
out = pathlib.Path(sys.argv[1])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r'C:/Users/codes/AppData/Local/ms-playwright/chromium-1255/chrome-win64/chrome.exe')
    pg = b.new_page(viewport={'width': 390, 'height': 258}, device_scale_factor=3)
    for name in ['hangul', 'english', 'numbers']:
        pg.goto((here/'built.html').as_uri() + '?page=' + name)
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(out/f'kb_{name}.png'))
    b.close()
