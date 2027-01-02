from playwright.sync_api import sync_playwright
U='http://localhost:8000/drive/?all=1&b=ws://localhost:9001&speed=4'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    h=b.new_context(viewport={'width':1280,'height':720}).new_page();h.on('pageerror',lambda e:er.append(str(e)));h.goto(U);h.wait_for_timeout(900);c=h.inner_text('.code')
    x=b.new_context(viewport={'width':390,'height':780}).new_page();x.on('pageerror',lambda e:er.append(str(e)));x.goto(U+'&j='+c);x.fill('#nm','Solo');x.click('.btn');h.wait_for_function('Host.ps.length==1');h.click('#go');x.wait_for_selector('#ok');x.click('#ok')   # no sensor: buttons appear
    x.wait_for_selector('[data-d]');print('fallback buttons ok');h.wait_for_function("Host.phase=='end'",timeout=60000);h.wait_for_selector('#again');t=h.inner_text('#ov h2');h.click('#same');h.wait_for_function("Host.phase=='ready'");print(t,'| replay ok',er)
