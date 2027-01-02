import sys
from playwright.sync_api import sync_playwright
import subprocess,glob,os
paths=[['yes','COLE','yes','yes','INES','no'],['no','HALE','no','no','JUNE','yes'],['yes','COLE','no','no','COLE','no'],['yes','COLE','yes','no','INES','yes']]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':640,'height':360});er=[];g.on('pageerror',lambda e:er.append(str(e)))
    CR=sys.argv[1]
    for pi in map(int,sys.argv[2:]):
        for f in glob.glob('/tmp/f*.png'):os.remove(f)
        g.goto('file:///home/claude/six/t.html');g.evaluate("window.XX='"+CR+"';window.SS={X:XX};window.G=story(SS);window.R=G.next()");ch=iter(paths[pi]);i=0
        while not g.evaluate("R.done"):
            k=g.evaluate("R.value.k")
            if k in('say','act'):
                g.evaluate("()=>{const s=R.value;Stage.apply({...s.v,pan:undefined},s.who);let c=document.getElementById('cc')||document.body.appendChild(Object.assign(document.createElement('div'),{id:'cc'}));c.style.cssText='position:fixed;left:4px;bottom:2px;color:#fff;background:#000;font:15px sans-serif;z-index:99';c.textContent=(s.who||'')+' '+(s.t||JSON.stringify(s.v).slice(0,80))}")
                g.wait_for_timeout(330);g.screenshot(path=f'/tmp/f{i:03}.png');i+=1;g.evaluate("window.R=G.next()")
            elif k=='choice': g.evaluate("v=>{window.R=G.next(v)}",next(ch))
            else: g.evaluate("window.R=G.next()")
        fs=sorted(glob.glob('/tmp/f*.png'));print(pi,len(fs),er)
        for part in range(0,len(fs),54): subprocess.run(['montage',*fs[part:part+54],'-tile','6x','-geometry','330x+2+2',f'/tmp/g{pi}_{part//54}.jpg'])
