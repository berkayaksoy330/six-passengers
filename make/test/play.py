# real host + phones; picks = list per choice or 'tie'
import sys,re,json
from playwright.sync_api import sync_playwright
U='http://localhost:8000/train/?b=ws://localhost:9001'
def play(b,plan,n=4,speed=12,shots=None):
    er=[];c=b.new_context(viewport={'width':1280,'height':720});h=c.new_page();h.on('pageerror',lambda e:er.append('host '+str(e)));h.on('console',lambda m:m.type=='error' and er.append(m.text))
    h.route('**/fonts.g*/**',lambda r:r.abort());h.goto(U+f'&speed={speed}');h.wait_for_timeout(600)
    code=h.inner_text('#code');ph=[]
    for i in range(n):
        x=b.new_context(viewport={'width':390,'height':780});p=x.new_page();p.on('pageerror',lambda e:er.append('phone '+str(e)));p.route('**/fonts.g*/**',lambda r:r.abort());p.goto(U+'&j='+code);p.fill('#nm',['Ali','Zeynep','Can','<b>Ece','Mert'][i]);p.click('#phone .btn');ph.append(p)
    h.wait_for_function(f"Game.players.length=={n}",timeout=9000)
    if shots: h.screenshot(path='/tmp/p_lobby.png')
    h.click('#start');done=set();k=0;tied=set()
    for t in range(3000):
        for i,p in enumerate(ph):
            b_=p.query_selector('[data-peek^=role]');
            if b_:b_.click()
            r=p.query_selector('[data-ready]:not([disabled])')
            if r:
                if shots and i<4:p.screenshot(path=f'/tmp/p_role{i}.png')
                r.click()
        st=h.evaluate("({ph:Game.phase,q:Game.q&&Game.q.k,again:Game.q&&Game.q.again,o:Game.q&&Game.q.opts&&Game.q.opts.map(x=>x[0]),e:Game.S&&Game.S.end})")
        if st['ph']=='vote' and st['q'] not in done:
            ok=True
            for i,p in enumerate(ph):
                try:p.wait_for_selector('.v',timeout=1500)
                except:ok=False;break
                g=st['q'].startswith('guess');v=st['o'][-1] if g else plan[k]
                if v=='X':v=h.evaluate('Game.X')
                if v=='H':v=[o for o in st['o'] if o!=h.evaluate('Game.X')][0]
                if v=='tie': v=st['o'][i%2]
                p.click(f'.v[data-v="{v}"]')
            if ok:
                if shots:h.screenshot(path=f'/tmp/p_v{k}{"b" if st["again"] else ""}.png');ph[0].screenshot(path=f'/tmp/p_ph{k}.png')
                done.add(st['q'])
                if not st['q'].startswith('guess') and not(plan[k]=='tie' and not st['again']):k+=1
        if st['ph']=='clue' and h.query_selector('#go'):
            for i,p in enumerate(ph):
                try:p.wait_for_selector('[data-sus]',timeout=1500);p.query_selector_all('[data-sus]')[i%3].click()
                except Exception as e:er.append('sus '+str(e)[:80])
            h.wait_for_timeout(200)
            if shots:h.screenshot(path='/tmp/p_clue.png');ph[1].screenshot(path='/tmp/p_phclue.png')
            g=h.query_selector('#go');g and g.click()
        if st['ph']=='end':break
        for p in (ph[:2] if t%15==0 else []):
            q=p.query_selector('[data-rx]')
            if q:
                try:q.click(timeout=200)
                except:pass
        h.wait_for_timeout(60)
    h.wait_for_timeout(400)
    if shots:h.screenshot(path='/tmp/p_end.png');ph[0].screenshot(path='/tmp/p_phend.png')
    out=(h.evaluate("Game.S.X+Game.S.end"),h.evaluate("JSON.stringify(Game.log)"),h.inner_text('#rt'),h.inner_text('#ra'),[p.inner_text('#phone h2') for p in ph]);[p.context.close() for p in ph];c.close();return out,er
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required'])
        print(play(b,['yes','HALE','tie','yes','X','no'],shots=1))
