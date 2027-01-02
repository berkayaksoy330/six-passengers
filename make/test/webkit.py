"""webkit.py film -> big screen and phones on the iPhone / Safari engine"""
import sys,time
from playwright.sync_api import sync_playwright
film=sys.argv[1];src=open('/home/claude/six/tools/run.py').read();ns={};exec(src[:src.index('with sync_playwright')].replace("film,bots,phones,speed,shot=sys.argv[1],*[int(x) for x in sys.argv[2:6]];runs=int(sys.argv[6]) if len(sys.argv)>6 else 1",""),ns);act=ns['act']
with sync_playwright() as p:
    b=p.webkit.launch();er=[];h=b.new_page(viewport={'width':1280,'height':720});h.on('pageerror',lambda e:er.append('H '+str(e)[:200]));h.goto(f'http://localhost:8000/?b=ws://localhost:9001&speed=6#{film}');h.wait_for_timeout(1500);c=h.evaluate('H.code');P=[]
    for n in('Ali','Zeynep','Can'):
        x=b.new_context(**p.devices['iPhone 13']).new_page();x.on('pageerror',lambda e:er.append('P '+str(e)[:200]));x.goto(f'http://localhost:8000/play/?j={c}&b=ws://localhost:9001');x.fill('#nm',n);x.click('#phone .btn');P.append(x)
    h.wait_for_function('H.hum().length==3',timeout=15000);h.click('#go');t=time.time();k=0;seen=set()
    while time.time()-t<300 and not h.evaluate("H.done&&H.where=='end'||window.__err"):
        if h.evaluate("!!document.querySelector('#nomic')"):h.click('#nomic')
        for x in P:
            q=act(x,h)
            if q and q not in seen:seen.add(q);x.screenshot(path=f'/tmp/wk_{film}_ph_{q}.png')
        h.wait_for_timeout(60)
        if int((time.time()-t)/6)>k:k+=1;h.screenshot(path=f'/tmp/wk_{film}_{k:02}.png')
    h.wait_for_timeout(800);h.screenshot(path=f'/tmp/wk_{film}_99.png');P[0].wait_for_timeout(500);P[0].screenshot(path=f'/tmp/wk_{film}_ph_end.png');print(film,round(time.time()-t),'s',h.evaluate('H.done&&H.done.end'),h.evaluate('window.__err||""')[:300],er[:5]);b.close()
