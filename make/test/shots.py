import sys,asyncio,json
from playwright.sync_api import sync_playwright
V=json.loads(open('/tmp/v.json').read())
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':800,'height':450});er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///home/claude/six/t.html')
    for i,(w,v) in enumerate(V):
        g.evaluate('([w,v])=>Stage.apply(v,w)',[w,v]);g.wait_for_timeout(250);g.screenshot(path=f'/tmp/s{i:02}.png')
    print(er)
import subprocess;subprocess.run(f"montage /tmp/s[0-9][0-9].png -tile 3x -geometry 620x+4+4 /tmp/m.png",shell=True)
