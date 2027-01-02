from playwright.sync_api import sync_playwright
P='[0,1,2,3,4].map(i=>({look:i,id:"x"+i}))'
J={'heist':f"S.van({P},'neutral')",'house':"HS.kitchen('red','94',{{AVA:'angry',DAN:'scared',MIA:'scared',ZOE:'scared'}})".replace('{{','{').replace('}}','}'),'hush':"NS.hall(3,.62)",'midnight':"MS.party({LENA:'scared',OSCAR:'scared',PRIYA:'scared',MAX:'angry'},'down')",'space':f"SS.cockpit({P},'scared')",'court':"CS.court('mad')"}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for f,j in J.items():
        h=b.new_page(viewport={'width':1200,'height':760});h.goto(f'http://localhost:8000/?all=1&b=ws://localhost:9001#{f}');h.wait_for_timeout(1300);h.evaluate("document.querySelector('#lob').hidden=true;document.querySelector('#home').hidden=true;H.pic(%s)"%j);h.wait_for_timeout(700);h.screenshot(path=f'/home/claude/six/site/posters/{f}.jpg',type='jpeg',quality=82);h.close()
    h=b.new_page(viewport={'width':1200,'height':760});h.goto('http://localhost:8000/train/?b=ws://localhost:9001');h.wait_for_timeout(1000);h.add_style_tag(content='.lob,#bar{display:none!important}#poster::after{display:none!important}');h.wait_for_timeout(300);h.screenshot(path='/home/claude/six/site/posters/train.jpg',type='jpeg',quality=82)
    h=b.new_page(viewport={'width':1200,'height':630});h.goto('http://localhost:8000/?b=ws://localhost:9001');h.wait_for_timeout(900);h.evaluate("document.querySelectorAll('.joinc,.crewl,.foot').forEach(e=>e.style.display='none')");h.wait_for_timeout(500);h.screenshot(path='/home/claude/six/site/posters/share.jpg',type='jpeg',quality=86)
    for s in (180,512):
        i=b.new_page(viewport={'width':s,'height':s});i.goto('file:///home/claude/six/site/icon.svg');i.screenshot(path=f'/home/claude/six/site/icon-{s}.png')
    h=b.new_page(viewport={'width':1280,'height':900});h.goto('http://localhost:8000/?b=ws://localhost:9001');h.evaluate('H.addBot();H.addBot();1');h.wait_for_timeout(900);h.screenshot(path='/tmp/home.png')
    h.evaluate("Home.open('house')");h.wait_for_timeout(700);h.screenshot(path='/tmp/lob.png');h=b.new_page(viewport={'width':390,'height':800});h.goto('http://localhost:8000/');h.wait_for_timeout(900);h.screenshot(path='/tmp/homem.png');b.close()
