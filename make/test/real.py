import sys;sys.path.insert(0,'tools')
from play import U
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);h=b.new_context(viewport={'width':1280,'height':720}).new_page();er=[];h.on('pageerror',lambda e:er.append(str(e)));h.goto(U+'&speed=6');h.click('#manual');h.click('[data-n="3"]')
    for _ in range(6):h.click('#panel .btn')
    pl=iter(['yes','COLE','yes','yes','INES','no']);i=0
    for v in pl:
        while not h.query_selector(f'[data-o="{v}"]'):
            q=h.query_selector('#panel .btn')
            if q:
                try:q.click(timeout=200)
                except:pass
            h.wait_for_timeout(30)
        h.screenshot(path=f'/tmp/r{i}.png');i+=1;h.click(f'[data-o="{v}"]');h.wait_for_timeout(600)
    h.evaluate("Game.speed=1");h.wait_for_function("Stage.st.frost==1",timeout=60000);h.wait_for_timeout(3200);h.screenshot(path='/tmp/r6.png');h.wait_for_function("Stage.st.bg=='platform'",timeout=60000);h.wait_for_timeout(1500);h.screenshot(path='/tmp/r7.png');h.evaluate("Game.speed=6");h.wait_for_function("Game.phase=='end'",timeout=90000);h.wait_for_timeout(500);h.screenshot(path='/tmp/r8.png')
    m=b.new_context(viewport={'width':390,'height':720}).new_page();m.goto(U);m.wait_for_timeout(800);m.screenshot(path='/tmp/r9.png');print(er)
