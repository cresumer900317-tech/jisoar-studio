import subprocess, sys, time, pathlib, socket
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
PY = sys.executable
port = 8765
srv = subprocess.Popen([PY, '-m', 'http.server', str(port), '--bind', '127.0.0.1', '--directory', str(ROOT)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try: socket.create_connection(('127.0.0.1', port), 0.2).close(); break
        except OSError: time.sleep(0.1)
    base = f'http://127.0.0.1:{port}/'
    jobs = [
        # (이름, 경로, 뷰포트, 배율, 브라우저, 기다림ms, 전체페이지)
        ('ch_preview_portrait', 'ch/card-hunter/preview/moss-forest.html', (390, 844), 3, 'pw', 4000, False),
        ('ch_preview_landscape', 'ch/card-hunter/preview/moss-forest.html', (844, 390), 3, 'pw', 4000, False),
        ('ch_preview_desktop', 'ch/card-hunter/preview/moss-forest.html', (1280, 800), 1, 'pw', 4000, False),
        ('ao_office_day', 'ao/office/index_clean.html?h=14', (1920, 1080), 1, 'chrome', 9000, False),
        ('ao_office_night', 'ao/office/index_clean.html?h=22', (1920, 1080), 1, 'chrome', 9000, False),
        ('ao_pixel_day', 'ao/office/pixel_clean.html?h=14', (1920, 1080), 1, 'chrome', 9000, False),
        ('ao_live_day', 'ao/live/index.html?h=14', (1920, 1080), 1, 'chrome', 9000, False),
    ]
    only = set(sys.argv[3:])
    exes = {'pw': r'C:/Users/codes/AppData/Local/ms-playwright/chromium-1255/chrome-win64/chrome.exe',
            'chrome': r'C:/Program Files/Google/Chrome/Application/chrome.exe'}
    with sync_playwright() as p:
        for name, path, vp, scale, br, wait, full in jobs:
            if only and name not in only: continue
            b = p.chromium.launch(executable_path=exes[br], args=['--autoplay-policy=no-user-gesture-required'])
            pg = b.new_page(viewport={'width': vp[0], 'height': vp[1]}, device_scale_factor=scale)
            errs = []
            pg.on('console', lambda m: errs.append(m.type + ': ' + m.text) if m.type in ('error', 'warning') else None)
            pg.on('requestfailed', lambda r: errs.append('failed: ' + r.url))
            pg.goto(base + path, wait_until='load')
            pg.wait_for_timeout(wait)
            pg.screenshot(path=str(OUT / f'{name}.png'), full_page=full)
            print(name, 'ok', errs[:5])
            b.close()
finally:
    srv.terminate(); srv.wait(5)
    print('server stopped', srv.returncode)
