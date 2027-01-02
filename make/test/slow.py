# normal speed, sound on, computer friends only: measures length and catches missing voices
import sys,time
from playwright.sync_api import sync_playwright
f=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);h=b.new_page(viewport={'width':960,'height':540});er=[];h.on('pageerror',lambda e:er.append(str(e)[:300]));h.on('console',lambda m:m.type in('error','warning') and 'ERR_' not in m.text and er.append(m.text[:200]))
    h.goto(f'http://localhost:8000/?all=1&b=ws://localhost:9001#{f}');h.wait_for_timeout(900);h.evaluate('for(let i=0;i<4;i++)H.addBot()');h.evaluate("(()=>{const o=Sound.speak.bind(Sound);window.__said=[];window.__miss=[];Sound.speak=id=>{Sound.raw[id]?__said.push(id):__miss.push(id);return o(id)}})()");h.click('#go');t=time.time()
    while time.time()-t<1100 and not h.evaluate("H.done&&H.where=='end'||window.__err"):
        if h.evaluate("!!document.querySelector('#nomic')"):h.click('#nomic')
        h.wait_for_timeout(500)
    print(f,round((time.time()-t)/60,1),'min',h.evaluate("H.done&&H.done.end"),'spoken',h.evaluate('__said.length'),'missing',h.evaluate('__miss'),'audio',h.evaluate('Sound.ctx?.state'),'music',h.evaluate('Score.name'),er[:4],h.evaluate('window.__err||""')[:200],flush=True);b.close()
