"""edge.py film -> a bad evening: a phone that never votes, one that dies and comes back, one that joins late, one on slow internet"""
import sys,time,random
from playwright.sync_api import sync_playwright
sys.argv=[sys.argv[0]]+sys.argv[1:];film=sys.argv[1]
src=open('/home/claude/six/tools/run.py').read();ns={};exec(src[:src.index('with sync_playwright')].replace("film,bots,phones,speed,shot=sys.argv[1],*[int(x) for x in sys.argv[2:6]];runs=int(sys.argv[6]) if len(sys.argv)>6 else 1",""),ns);act=ns['act']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']);er=[]
    h=b.new_page(viewport={'width':1280,'height':720});h.on('pageerror',lambda e:er.append('H '+str(e)[:300]));h.goto(f'http://localhost:8000/?all=1&b=ws://localhost:9001&speed=6#{film}');h.wait_for_timeout(900);code=h.evaluate('H.code');P=[]
    def join(n):
        c=b.new_context(viewport={'width':360,'height':640});x=c.new_page();x.on('pageerror',lambda e:er.append('P '+str(e)[:300]));t=time.time();x.goto(f'http://localhost:8000/play/?j={code}&b=ws://localhost:9001');x.fill('#nm',n);x.click('#phone .btn');x.wait_for_function("P.s");P.append(x);print(n,'joined in',round(time.time()-t,1),'s');return x
    for n in('Good','Silent','Dies','Slow'):join(n)
    s=P[3].context.new_cdp_session(P[3]);s.send('Network.enable');s.send('Network.emulateNetworkConditions',{'offline':False,'latency':700,'downloadThroughput':20000,'uploadThroughput':10000})
    h.wait_for_function('H.hum().length==4');h.click('#go');t0=time.time();st=0
    while time.time()-t0<420 and not h.evaluate("H.done&&H.where=='end'||window.__err"):
        if h.evaluate("!!document.querySelector('#nomic')"):h.click('#nomic')
        T=time.time()-t0
        if st==0 and T>12:P[2].context.set_offline(True);P[2].close();st=1;print('one phone died')
        if st==1 and T>20:join('Late');st=2
        for i,x in enumerate(P):
            if i!=1 and not x.is_closed():act(x,h)
        h.wait_for_timeout(60)
    print(film,round(time.time()-t0),'s',h.evaluate('H.done&&H.done.end'),'ERR',h.evaluate('window.__err||""')[:500],er[:5],'people',h.evaluate('H.ps.map(p=>p.name+(p.on?"":" (gone)")).join()'));h.screenshot(path=f'/tmp/edge_{film}.png');b.close()
