import sys,random
from playwright.sync_api import sync_playwright
U='http://localhost:8000/heist/?b=ws://localhost:9001'
def run(b,n,steal,speed,shots=0):
    er=[]
    def pg(w,h,u):
        x=b.new_context(viewport={'width':w,'height':h}).new_page();x.on('pageerror',lambda e:er.append(str(e)[:200]));x.goto(u);return x
    h=pg(1280,720,U+f'&speed={speed}');h.wait_for_selector('.code');c=h.inner_text('.code');P=[]
    for i,nm in enumerate(['Ali','Zeynep','Can','Ece','Mert','Su'][:n]):
        x=pg(390,780,U+'&j='+c)
        if shots and i==0:x.wait_for_timeout(300);x.screenshot(path='/tmp/h_join.png')
        x.fill('#nm',nm);x.click(f'[data-l="{i}"]');x.click('#phone .btn');P.append(x)
    h.wait_for_function(f'Host.ps.length=={n}',timeout=9000);h.wait_for_timeout(300);s=0
    def shot(t):
        if shots:h.screenshot(path=f'/tmp/h{t}.png')
    shot('00');h.click('#go');seen=set();i=0
    while not h.evaluate('!!Host.done') and i<6000:
        i+=1
        for j,x in enumerate(P):
            v=x.evaluate("()=>{const v=Phone.v;return v&&v.sid===Phone.s?.sid?{k:v.kind,key:v.k,a:Phone.a,ok:Phone.ok,got:Phone.got,o:v.o,r:v.ready}:null}")
            if not v:continue
            try:
                if v['k']=='msg' and v['r'] and not v['a']:x.click('[data-a]',timeout=300)
                elif v['k']=='pick' and v['a'] is None:
                    o=x.query_selector_all('[data-a]');ss=[a[0] for a in v['o']]
                    x.click(f'[data-a="{"steal" if j<steal else "split"}"]',timeout=300) if 'split' in ss else random.choice(o).click(timeout=300)
                elif v['k']=='text' and not v['a']:x.fill('#tx',random.choice(['I am the moon inspector.','My dog lives here now.','<b>I got lost</b> on the way to the toilet.','I am Gary.']));x.click('#sn',timeout=300)
                elif v['k']=='hold':
                    look=h.evaluate("document.querySelector('#gf')?.style.display===''");x.evaluate(f"()=>{{const e=document.querySelector('#hd');e.dispatchEvent(new PointerEvent('{'pointerup' if look else 'pointerdown'}',{{pointerId:1}}))}}")
                elif v['k']=='pad' and not v['got']:
                    code=[None]*4
                    for y in P:
                        q=y.evaluate("Phone.v&&Phone.v.kind=='code'?Phone.v.c:null")
                        for a,sym in q or []:code[a]=sym
                    if all(code):
                        for sym in code:x.click(f'[data-s="{sym}"]',timeout=400);x.wait_for_timeout(40)
                elif v['k']=='drive' and not v['ok']:x.click('#ok',timeout=300)
            except Exception as e:pass
            if shots and v['k'] not in seen and j>0 or (shots and v['k'] in('hold','pad','drive') and v['k'] not in seen):
                x.wait_for_timeout(60);x.screenshot(path=f'/tmp/hp_{v["k"]}.png');seen.add(v['k'])
        if shots and i%shots==0:s+=1;shot(f'{s:02}')
        h.wait_for_timeout(40)
    h.wait_for_timeout(900);shot('99');d=h.evaluate('Host.done');rr=h.evaluate("({rac:Host.R.rac,vent:Host.R.vent,locks:Host.R.locks,wrong:Host.R.wrong,cop:Host.R.cop?.name,tied:Host.R.tied?.name,loot:Host.loot})");ends=[x.inner_text('#phone h2') for x in P];[x.context.close() for x in P];h.context.close();return d,rr,ends,er
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        for a in eval(sys.argv[1]):print(*run(b,*a),sep='\n  ',flush=True)
