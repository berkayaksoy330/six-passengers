"""png -> webp for the site"""
from PIL import Image;import glob,os,sys
S='/home/claude/six/site/';os.makedirs(S+'toys',exist_ok=True)
for f in glob.glob('/home/claude/studio/spr/*.png'):
    o=S+'toys/'+os.path.basename(f)[:-4]+'.webp'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f):Image.open(f).convert('RGBA').save(o,quality=84,alpha_quality=88,method=6)
for d in('court','heist','hush','core'):
    for f in glob.glob(f'/home/claude/studio/{d}/*.png'):
        n=os.path.basename(f)[:-4];dd='core' if n=='nose' else d;os.makedirs(S+dd+'/p',exist_ok=True);o=f'{S}{dd}/p/{n}.webp'
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f):
            im=Image.open(f)
            if n.startswith('r_') or n in('city','dial'):
                if n!='dial':im=im.crop(im.getbbox())
                k={'city':1800,'dial':960}.get(n,520)/max(im.size);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS) if k<1 else im
            im.save(o,quality=82,alpha_quality=88,method=6)
