import sys,time,json,collections
from playwright.sync_api import sync_playwright
films=sys.argv[1].split(',');reps=int(sys.argv[2]);speed=sys.argv[3] if len(sys.argv)>3 else '14'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    for f in films:
        ends=collections.Counter();bad=[];T=[]
        h=b.new_page(viewport={'width':1280,'height':720});er=[];h.on('pageerror',lambda e:er.append(str(e)[:300]));h.on('console',lambda m:m.type in('error','warning') and 'ERR_' not in m.text and '404' not in m.text and er.append(m.text[:300]))
        h.goto(f'http://localhost:8000/?all=1&b=ws://localhost:9001&speed={speed}');h.wait_for_timeout(800)
        for r in range(reps):
            n=[2,3,4,5,8,6,7][r%7];n=max(n,3) if f=='court' else n
            h.evaluate("(n)=>{H.ps=[];for(let i=0;i<n;i++)H.ps.push({id:'b'+i,name:'Bot '+i,look:i,bot:1,on:true,seen:9e15});H.done=null}",n);h.evaluate("(f)=>Home.open(f)",f);h.wait_for_timeout(150);h.evaluate("Home.start(FILMS.find(x=>x.id===H.film.id))");t=time.time()
            while time.time()-t<150 and not h.evaluate("H.done&&H.where=='end'||window.__err"):
                if h.evaluate("!!document.querySelector('#nomic')"):h.click('#nomic' if r%2 else '#mic')
                h.wait_for_timeout(120)
            d=h.evaluate('H.done');T.append(round(time.time()-t));e=h.evaluate('window.__err||""')
            if not d or e:bad.append((n,e[:500] or 'TIMEOUT: '+h.inner_text('#pn')[:120]));h.evaluate('window.__err=null')
            else:ends[d['end']]+=1
            h.evaluate('H.leave()');h.wait_for_timeout(200)
        print(f,dict(ends),'bad',bad,'err',list(dict.fromkeys(er))[:4],'s',T,flush=True);h.close()
    b.close()
