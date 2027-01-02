"""dark.py bots phones speed secs -> Lights Out with simulated phones. Each phone gets a fake microphone, and a voice lands on all phones with different loudness, like in one living room"""
import sys,random,time,json,math
from playwright.sync_api import sync_playwright
bots,phones,speed,secs=[int(x) for x in sys.argv[1:5]];NM=['Ali','Zeynep','Can','Ece','Mert'][:phones]
MIC="""navigator.mediaDevices.getUserMedia=async()=>{const c=window.__c=new AudioContext(),b=c.createBuffer(1,c.sampleRate*2,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;const s=c.createBufferSource();s.buffer=b;s.loop=true;const g=window.__g=c.createGain();g.gain.value=.0012;const o=c.createMediaStreamDestination();s.connect(g).connect(o);s.start();return o.stream};window.__lv=db=>{window.__g&&(window.__g.gain.value=Math.pow(10,db/20))}"""
# dB at phone i when s talks normally: 0.3 m to own phone, 0.8-2 m to the others
pos=[(0,0),(.9,.1),(1.9,.5),(.6,1.3),(1.7,1.6)];room=lambda s,i:-24-20*math.log10((.35 if s==i else math.dist(pos[s],pos[i]))/.35)*.8
def speak(P,s,extra=0,jit=2.5):
    for i,x in enumerate(P):x.evaluate('d=>__lv(d)',max(-58,room(s,i)+extra+random.uniform(-jit,jit)))
def quiet(P):
    for x in P:x.evaluate('d=>__lv(d)',-58)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']);er=[]
    h=b.new_page(viewport={'width':1280,'height':720});h.on('pageerror',lambda e:er.append('H '+str(e)[:400]));h.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and er.append(m.text[:300]));h.goto(f'http://localhost:8000/?try=dark&b=ws://localhost:9001&speed={speed}#dark');h.wait_for_timeout(900);code=h.evaluate('H.code');P=[]
    for n in NM:
        x=b.new_context(viewport={'width':390,'height':780},has_touch=True).new_page();x.add_init_script(MIC);x.on('pageerror',lambda e:er.append('P '+str(e)[:300]));x.goto(f'http://localhost:8000/play/?j={code}&b=ws://localhost:9001');x.fill('#nm',n);x.click('#phone .btn');P.append(x)
    if phones:h.wait_for_function(f'H.hum().length=={phones}',timeout=15000)
    for i in range(bots):h.evaluate('H.addBot()')
    h.click('#go');
    for x in P:x.wait_for_selector('#wm',timeout=20000);x.click('#wm')
    shots=0;t0=time.time();said=set();good=bad=0
    def snap(n):h.screenshot(path=f'/tmp/dk_{n}.png')
    while time.time()-t0<60 and phones:
        t=h.evaluate("document.querySelector('#pn').innerText")
        who=[i for i,n in enumerate(NM) if f'{n}, say your name' in t.replace('\n',' ') or t.upper().startswith(n.upper()+', SAY')]
        if who:
            if who[0] not in said:
                said.add(who[0]);h.wait_for_timeout(600);snap('cal') if who[0]==0 else 0
                for _ in range(14):speak(P,who[0]);h.wait_for_timeout(70)
                quiet(P)
        elif 'one at a time' in t.lower():
            for k in range(12):
                s=random.randrange(phones);e=random.uniform(-3,5)
                for _ in range(8):speak(P,s,e);h.wait_for_timeout(60)
                g=h.evaluate("()=>{const g=Ears.guess();return g&&[H.by(g.who)?.name,+g.over.toFixed(1),+g.sure.toFixed(2)]}");ok=g and g[0]==NM[s];good+=bool(ok);bad+=not ok
                if k==3:snap('who')
                quiet(P);h.wait_for_timeout(420)
            break
        h.wait_for_timeout(60)
    if phones:print('voice matched',good,'of',good+bad,'refs',h.evaluate("Object.values(Ears.m).map(o=>[+o.base.toFixed(0),+o.ref.toFixed(0)])"))
    h.wait_for_selector('#dk',timeout=40000);t0=time.time();k=0;last=0
    while time.time()-t0<secs and not h.evaluate("H.done&&H.where=='end'||window.__err"):
        h.wait_for_timeout(250)
        for i,x in enumerate(P):
            if random.random()<.12:x.evaluate("()=>{const a=Math.random()*6.28,l=Math.random()<.2?1:.6;Walk.x=Math.cos(a)*l;Walk.y=Math.sin(a)*l}")
            if random.random()<.1:x.evaluate("()=>{Walk.b=Walk.i.act?1:0;if(Walk.b)Walk.x=Walk.y=0}")
        if P and random.random()<.03*speed:
            s=random.randrange(phones);speak(P,s,random.choice([-16,-16,0,9]));h.wait_for_timeout(420);quiet(P)
        if time.time()-last>max(2,secs/14):last=time.time();snap(f'g{k:02}');k+=1;[x.screenshot(path=f'/tmp/dk_p{k:02}.png') for x in P[:1]]
    h.wait_for_timeout(900);snap('end');print(round(time.time()-t0),'s',json.dumps(h.evaluate('H.done'),ensure_ascii=False),'ERR',h.evaluate('window.__err||""')[:500],er[:6],'direct',h.evaluate("Object.values(H.film?.pad||{}).map(o=>!!o.dir)"));b.close()
