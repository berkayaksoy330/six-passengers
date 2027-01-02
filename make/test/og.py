from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');h=b.new_page(viewport={'width':1200,'height':630});h.goto('http://localhost:8000/?b=ws://localhost:9001');h.wait_for_timeout(900)
    h.add_style_tag(content='.how,.names,.row,#joinbox,.note,#tip,#net,#codeform{display:none!important}.lob{grid-template-columns:1fr!important}.lob h1{font-size:170px!important;max-width:560px}.lob .tag{font-size:34px!important;margin-bottom:0!important}#poster::after{background:linear-gradient(90deg,rgba(5,7,16,.9) 0,rgba(5,7,16,.5) 45%,transparent 75%)!important}');h.wait_for_timeout(300);h.screenshot(path='/home/claude/repo/og.png')
    for w,ht,f in [(1366,768,'a'),(1920,1080,'b')]:
        q=b.new_page(viewport={'width':w,'height':ht});q.goto('http://localhost:8000/?b=ws://localhost:9001');q.wait_for_timeout(800);q.screenshot(path=f'/tmp/L{f}.png')
