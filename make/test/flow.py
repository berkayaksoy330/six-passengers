from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);er=[]
    h=b.new_page(viewport={'width':1280,'height':720});h.on('pageerror',lambda e:er.append('H '+str(e)[:300]));h.goto('http://localhost:8000/?all=1&b=ws://localhost:9001&speed=5');h.wait_for_timeout(700);code=h.evaluate('H.code');P=[]
    for n in ['Ali','Zeynep','Can']:
        x=b.new_context(viewport={'width':390,'height':780}).new_page();x.on('pageerror',lambda e:er.append('P '+str(e)[:300]));x.goto(f'http://localhost:8000/?j={code}&b=ws://localhost:9001');x.wait_for_url('**/play/**');x.fill('#nm',n);x.click('#phone .btn');P.append(x)
    h.wait_for_function('H.hum().length==3');h.wait_for_timeout(600);print('ballot:',P[0].inner_text('h2'));P[0].screenshot(path='/tmp/fl_vote.png')
    for x in P[:2]:x.click('[data-a=court]')
    P[2].click('[data-a=heist]');h.wait_for_timeout(500);print('fav:',h.inner_text('#vbar'));h.screenshot(path='/tmp/fl_home.png')
    h.click('#vbar button');h.wait_for_timeout(600);print('captain remote:',P[0].inner_text('.rcb').replace('\n',' | '),'| others have it:',P[1].query_selector('.rcb') is not None);P[0].screenshot(path='/tmp/fl_lob.png')
    P[0].click('[data-rc=bot]');h.wait_for_timeout(400);print('crew',h.evaluate('H.ps.length'));P[0].click('[data-rc=start]');h.wait_for_function("H.where=='film'");h.wait_for_timeout(2500);print('needsound shown:',h.evaluate("!document.querySelector('#needsound').hidden"));P[0].click('[data-rc=pause]');h.wait_for_timeout(400);print('paused',h.evaluate('H.paused'),P[0].inner_text('.rcb').split('\n')[0]);t=h.evaluate('H.now()');h.wait_for_timeout(700);print('clock stands still',h.evaluate('H.now()')==t);P[0].click('[data-rc=pause]');h.wait_for_timeout(300)
    P[1].reload();P[1].wait_for_timeout(1200);print('reloaded phone:',P[1].inner_text('#phone')[:60].replace('\n',' | '))
    P[0].click('[data-rc=leave]');P[0].click('[data-rc=leave]');h.wait_for_timeout(700);print('where',h.evaluate('H.where'),'| phone:',P[0].inner_text('h2'))
    h.evaluate("Home.open('court')");h.wait_for_timeout(300);h.click('#go');h.wait_for_timeout(9000);print('court running',h.evaluate('H.where'),'| phone:',P[0].inner_text('#phone')[:70].replace('\n',' | '));P[0].click('[data-rc=pause]');h.wait_for_timeout(600);print('paused',h.evaluate('H.paused'));P[0].click('[data-rc=pause]');h.wait_for_timeout(300);h.evaluate('H.leave()');h.wait_for_timeout(500)
    h.reload();h.wait_for_timeout(2500);print('host reload keeps room:',h.evaluate('H.code')==code,h.evaluate('H.hum().length'),P[2].inner_text('h2'));print('errors',er);b.close()
