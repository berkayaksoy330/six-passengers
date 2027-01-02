import sys
from playwright.sync_api import sync_playwright
# usage: shot.py url out [w h] [js]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');a=sys.argv;h=b.new_page(viewport={'width':int(a[3]) if len(a)>3 else 1280,'height':int(a[4]) if len(a)>4 else 720})
    h.on('pageerror',lambda e:print('ERR',e));h.on('console',lambda m:m.type=='error' and print('CON',m.text[:200]));h.goto(a[1]);h.wait_for_timeout(1200)
    if len(a)>5:print(h.evaluate(a[5]));h.wait_for_timeout(700)
    h.screenshot(path=a[2]);b.close()
