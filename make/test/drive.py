import math
from playwright.sync_api import sync_playwright
U='http://localhost:8000/drive/?b=ws://localhost:9001'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);er=[]
    def pg(w,h,u):
        x=b.new_context(viewport={'width':w,'height':h}).new_page();x.on('pageerror',lambda e:er.append(str(e)));x.goto(u);return x
    h=pg(1280,720,U);h.wait_for_timeout(1200);h.screenshot(path='/tmp/d0.png');code=h.inner_text('.code');P=[]
    for n in ['Ali','Zeynep','Can','Ece']:
        x=pg(390,780,U+'&j='+code);x.fill('#nm',n);x.click('.btn');P.append(x)
    h.wait_for_function('Host.ps.length==4');h.click('#go')
    for x in P:x.wait_for_selector('[data-v]');x.click('[data-v] >> nth=0')
    h.wait_for_function("Host.phase=='ready'");h.wait_for_timeout(300);h.screenshot(path='/tmp/d1.png');D=P[0]
    D.wait_for_selector('#ok');D.screenshot(path='/tmp/e0.png')
    # simulated phone sensor: right turn = clockwise
    D.evaluate("()=>{window.ang=0;setInterval(()=>{const e=new Event('devicemotion');e.accelerationIncludingGravity={x:-9.8*Math.sin(ang),y:9.8*Math.cos(ang),z:1};dispatchEvent(e)},16)}")
    D.click('#ok');h.wait_for_function("Host.phase=='drive'",timeout=9000);sh=0;mode='auto'
    for i in range(1500):
        r=h.evaluate("()=>{const t=Road.things.filter(o=>o.z>1&&!o.done).sort((a,b)=>a.z-b.z),z=t[0]&&t[0].z,bl=t.filter(o=>o.z<z+.5).map(o=>o.x),f=[-.66,0,.66].filter(l=>!bl.includes(l)).sort((a,b)=>Math.abs(a-Road.x)-Math.abs(b-Road.x));return [Host.phase,z&&z<9?f[0]:0,Road.x,Road.t,Host.direct,Host.ms,Road.hits,Road.vx]}")
        if r[0]=='end':break
        want=max(-1,min(1,(r[1]-r[2])*2.6-r[7]*.25)) if r[3]<34 else .1
        D.evaluate(f"window.ang={want*.62}")
        if i in(60,200,420) :h.screenshot(path=f'/tmp/d{2+sh}.png');sh+=1
        if i==200:D.screenshot(path='/tmp/e1.png')
        for j,x in enumerate(P[1:]):
            if i>100 and j==0 and not globals().get('w') and x.query_selector('.big b'):x.screenshot(path='/tmp/e2.png');w=1
        h.wait_for_timeout(25)
        if i%60==0:print([round(v,2) if isinstance(v,float) else v for v in r])
    h.wait_for_timeout(1500);h.screenshot(path='/tmp/d5.png');print(h.inner_text('#ov'),er);c=[i for i,x in enumerate(P) if x.evaluate('Phone.cop')];print('cop',c)
