import sys;sys.path.insert(0,'tools')
from play import U
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);h=b.new_context(viewport={'width':1280,'height':720}).new_page();h.goto(U+'&speed=8');h.wait_for_timeout(700);code=h.inner_text('#code');P=[]
    for n in ['Ali','Su','Can']:
        x=b.new_context(viewport={'width':390,'height':780}).new_page();x.goto(U+'&j='+code);x.fill('#nm',n);x.click('#phone .btn');P.append(x)
    h.wait_for_function("Game.players.length==3");h.click('#start')
    for x in P:x.wait_for_selector('[data-peek]');x.click('[data-peek]');x.click('[data-ready]')
    role=P[0].evaluate("Phone.pv.bad");P[0].reload()   # player refreshes the page mid-game
    for x in P:x.wait_for_selector('.v',timeout=60000);x.click('.v')
    print('rejoined, same role:',role==P[0].evaluate("Phone.pv.bad"),'players',h.evaluate("Game.players.length"))
    y=b.new_context(viewport={'width':390,'height':780}).new_page();y.goto(U+'&j='+code);y.fill('#nm','Late');y.click('#phone .btn');h.wait_for_function("Game.players.some(p=>p.name=='Late')",timeout=9000)
    for x in P+[y]:x.wait_for_selector('[data-sus]',timeout=60000)
    print('late player got:',y.inner_text('.secret').replace(chr(10),' '));y.context.close()
    P[2].context.close();h.wait_for_function("Game.players.filter(p=>p.on).length==2",timeout=40000);print('left player no longer waited for')
    h.screenshot(path='/tmp/lob2.png')
    h2=b.new_context(viewport={'width':1366,'height':768}).new_page();h2.goto(U);h2.wait_for_timeout(1500);h2.screenshot(path='/tmp/lob.png');h3=b.new_context(viewport={'width':390,'height':780}).new_page();h3.goto(U);h3.wait_for_timeout(1000);h3.screenshot(path='/tmp/lobm.png')
