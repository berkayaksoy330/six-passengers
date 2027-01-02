"""run.py film bots phones speed shot_ms [runs]  -> plays a film to the end with computer friends and simulated phones"""
import sys,random,time,json,os,glob
from playwright.sync_api import sync_playwright
film,bots,phones,speed,shot=sys.argv[1],*[int(x) for x in sys.argv[2:6]];runs=int(sys.argv[6]) if len(sys.argv)>6 else 1
TX=['I am the moon inspector.','My dog lives here now.','I got <b>lost</b>.','It was a dare.','I was asleep the whole time.']
def act(x,h):
    v=x.evaluate("()=>{const v=P.v;return v&&v.sid===P.s?.sid?{k:v.kind,key:v.k,a:P.a,ok:P.ok,got:P.got,o:v.o,r:v.ready,obj:v.obj,c:v.c&&v.c.length}:null}")
    if not v:return None
    k=v['k']
    try:
        if v['r'] and not v['a']:x.click('#phone .btn',timeout=250)
        elif k=='msg' and v['obj'] and not v['a'] and random.random()<.05:x.click('#obj',timeout=250)
        elif k=='pick' and v['a'] is None:random.choice(x.query_selector_all('[data-a]')).click(timeout=250)
        elif k=='text' and not v['a'] and x.query_selector('#mx'):
            x.fill('#mx',random.choice(['my dentist','forty angry geese','a "used" <b>sofa</b>','Ece','the wifi password','my grandmother\'s secret boyfriend']),timeout=250);(x.click(random.choice(['[data-two=t]','[data-two=l]']),timeout=250) if x.query_selector('[data-two]') else x.click('#ms',timeout=250))
        elif k=='text' and not v['a']:x.fill('#tx',random.choice(TX),timeout=250);x.click('#sn',timeout=250)
        elif k in('hold','holdon'):x.evaluate("()=>{const e=document.querySelector('#hd')||document.querySelector('#th');e&&e.dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}))}")
        elif k=='ring':x.evaluate("()=>document.querySelector('#hang')?.dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}))")
        elif k=='mash':x.evaluate("()=>{for(let i=0;i<4;i++)document.querySelector('#mash')?.dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}))}")
        elif k=='drive' and not v['ok']:x.click('#ok',timeout=250)
        elif k=='panel':
            x.evaluate("(o)=>{for(const a of Object.values(o))document.querySelector(`[data-c=\"${a[0]}\"][data-x=\"${a[1]}\"]`)?.dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}))}",h.evaluate("(id)=>(window.__ord?__ord():[]).filter(o=>o.q===id).map(o=>[o.i,o.x])",x.evaluate("P.id")))
    except Exception:pass
    return k
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    for f in glob.glob(f'/tmp/r_{film}_*.png'):os.remove(f)
    for r in range(runs):
        er=[];h=b.new_page(viewport={'width':1280,'height':720});h.on('pageerror',lambda e:er.append(str(e)[:300]));h.on('console',lambda m:m.type in('error','warning') and 'ERR_' not in m.text and er.append(m.text[:300]))
        h.goto(f'http://localhost:8000/?all=1&b=ws://localhost:9001&speed={speed}#{film}');h.wait_for_function('window.H||1');h.wait_for_timeout(700)
        for i in range(bots):h.evaluate('H.addBot()')
        P=[];code=h.evaluate('H.code')
        for i in range(phones):
            x=b.new_context(viewport={'width':390,'height':780}).new_page();x.on('pageerror',lambda e:er.append('PHONE '+str(e)[:300]));x.goto(f'http://localhost:8000/play/?j={code}&b=ws://localhost:9001');x.fill('#nm',['Ali','Zeynep','Can','Ece','Mert','Su'][i]);x.click('#phone .btn');P.append(x)
        if phones:h.wait_for_function(f'H.hum().length=={phones}',timeout=9000)
        h.click('#go');t0=last=time.time();n=0;seen=set()
        while time.time()-t0<560:
            if h.evaluate('H.done&&H.where=="end"||window.__err'):break
            if h.evaluate("!!document.querySelector('#mic:not(:disabled)')"):h.click('#mic' if os.environ.get('MIC') else '#nomic')
            for j,x in enumerate(P):
                k=act(x,h)
                if shot and k and k not in seen and k!='msg':x.wait_for_timeout(50);x.screenshot(path=f'/tmp/r_{film}_ph_{k}.png');seen.add(k)
            if shot and time.time()-last>shot/1000:last=time.time();h.screenshot(path=f'/tmp/r_{film}_{r}{n:03}.png');n+=1
            h.wait_for_timeout(50)
        h.wait_for_timeout(900)
        if shot:
            h.screenshot(path=f'/tmp/r_{film}_{r}999.png')
            for x in P[:1]:x.wait_for_timeout(600);x.screenshot(path=f'/tmp/r_{film}_ph_zend.png',full_page=True)
        print(round(time.time()-t0),'s',json.dumps(h.evaluate('H.done'),ensure_ascii=False),'ERR',h.evaluate('window.__err||""')[:600],er[:6],flush=True);[x.context.close() for x in P];h.close()
    b.close()
