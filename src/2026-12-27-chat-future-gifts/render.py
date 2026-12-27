import re,sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
B=open('/home/claude/card-images/src/2026-12-21-c/tools/rj-face.b64').read().strip()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    for _,(a,f,t0) in json.load(open('out.json')).items():
        t=open('h/'+f+'.html').read(); assert not re.search('[\u2013\u2014]',t),'DASH'
        assert '__FACE__' in t; open('/tmp/r.html','w').write(t.replace('__FACE__',B))
        pg.goto('file:///tmp/r.html'); pg.wait_for_timeout(400); pg.evaluate('document.fonts.ready')
        print(f,pg.evaluate('''()=>{const c=document.querySelector('.content'),r={over:[]};const F=(document.querySelector('.footer')||document.querySelector('footer')).getBoundingClientRect();
        const L=[...c.children].pop().getBoundingClientRect(); r.doc=document.documentElement.scrollHeight; r.footTop=Math.round(F.top); r.lastBottom=Math.round(L.bottom); r.footBottom=Math.round(F.bottom);
        document.querySelectorAll('.hl').forEach(e=>{const q=document.createRange();q.selectNodeContents(e);const z=q.getBoundingClientRect();r.over.push('hl '+Math.round(z.left)+'-'+Math.round(z.right))});
        document.querySelectorAll('.cd,.rw,.rw>div,.pn').forEach(e=>{if(e.scrollHeight>e.clientHeight+1&&e.clientHeight||e.scrollWidth>e.clientWidth+1&&e.clientWidth) r.over.push(e.className+' '+(e.scrollHeight-e.clientHeight)+'/'+(e.scrollWidth-e.clientWidth)+' '+e.textContent.slice(0,40))});
        r.face=document.querySelector('.rj-face').naturalWidth; return r}'''))
        pg.screenshot(path='/tmp/r.png'); im=Image.open('/tmp/r.png').convert('RGB').resize((1080,1350),Image.LANCZOS)
        im.save('o/'+f+'.jpg','JPEG',quality=90,optimize=True,subsampling=0)
        w=Image.new('RGB',(580,450),'#888'); w.paste(im.resize((360,450),Image.LANCZOS),(0,0)); w.paste(im.resize((200,250),Image.LANCZOS),(370,0)); w.save('/tmp/small.png')
    b.close()
