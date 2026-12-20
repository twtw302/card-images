import sys,re,subprocess
from playwright.sync_api import sync_playwright
from PIL import Image
B64=open('/tmp/claude-0/w/face.b64').read().strip()
for src in sys.argv[1:]:
    t=open(src).read()
    if re.search(r'[\u2013\u2014]',t): print('DASH in',src)
    t=t.replace('__FACE__',B64)
    open('/tmp/claude-0/w/_r.html','w').write(t)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
        pg.goto('file:///tmp/claude-0/w/_r.html'); pg.wait_for_timeout(500)
        info=pg.evaluate('''()=>{const c=document.querySelector('.content');const r={contentScroll:c.scrollHeight,contentClient:c.clientHeight,over:[]};
        document.querySelectorAll('.hl, .content *').forEach(e=>{if(e.scrollWidth>e.clientWidth+1 && getComputedStyle(e).overflow!='visible') r.over.push(e.className)});
        document.querySelectorAll('.hl').forEach(e=>{const w=e.getBoundingClientRect().width; if(w>984) r.over.push('hl '+w)});
        const f=document.querySelector('.footer').getBoundingClientRect(); const last=[...c.children].pop().getBoundingClientRect(); r.gap=f.top-last.bottom; return r}''')
        out=src.replace('.html','')
        pg.screenshot(path=out+'_2x.png'); b.close()
    im=Image.open(out+'_2x.png').convert('RGB').resize((1080,1350),Image.LANCZOS)
    im.save(out+'.jpg','JPEG',quality=90,optimize=True,subsampling=0)
    im.resize((360,450),Image.LANCZOS).save(out+'_360.png'); im.resize((200,250),Image.LANCZOS).save(out+'_200.png')
    print(src,info)
