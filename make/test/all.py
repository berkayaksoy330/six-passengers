import sys;sys.path.insert(0,'tools')
from play import play,U
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
    for plan,n in [(['no','COLE','yes','no','H','no'],5),(['yes','HALE','no','yes','X','yes'],3),(['yes','HALE','yes','yes','X','no'],4),(['no','HALE','no','no','H','yes'],5),(['tie']*6,2),(['yes','COLE','yes','yes','COLE','yes'],4)]:
        o,e=play(b,plan,n,speed=25);print(o[0],o[2],'|',o[3].replace(chr(10),' / '),o[4],e)
    # manual mode + resume after a reload
    c=b.new_context(viewport={'width':1280,'height':720});h=c.new_page();er=[];h.on('pageerror',lambda e:er.append(str(e)));h.goto(U+'&speed=25');h.click('#manual');h.click('[data-n="4"]')
    def drive(until):
        for _ in range(2500):
            if h.evaluate(until):return True
            for s in ['#panel .btn','[data-o]']:
                q=h.query_selector(s)
                if q:
                    try:q.click(timeout=300)
                    except:pass
                    break
            h.wait_for_timeout(30)
    print('bag',drive("Object.keys(Game.log||{}).length>=3"));a=h.evaluate("[JSON.stringify(Game.S),JSON.stringify(Game.log)]");h.reload();h.wait_for_selector('#resume:not([hidden])');h.click('#resume');print('resumed',drive("Game.phase=='end'"),a,h.evaluate("[JSON.stringify(Game.S),JSON.stringify(Game.log)]"),er);h.screenshot(path='/tmp/man.png')
    # real speed with sound: a phone drops and returns
    c=b.new_context(viewport={'width':1280,'height':720});h=c.new_page();h.on('pageerror',lambda e:er.append(str(e)));h.goto(U);h.click('#manual');h.click('[data-n="3"]')
    for _ in range(6):h.click('#panel .btn')
    import time;h.wait_for_function("Game.phase=='vote'",timeout=90000) if h.wait_for_function("Game.S",timeout=9000) else 0;h.wait_for_timeout(300)
    print('audio',h.evaluate("[Object.keys(Sound.raw).length,Object.keys(Sound.buf).length,Sound.ctx.state,Sound.ctx.currentTime]"),er);h.screenshot(path='/tmp/real.png')
