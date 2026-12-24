"""render.py card.html outprefix : fills __FACE__ on a temp copy, renders 2x, writes outprefix.jpg (1080x1350), -360.png, -200.png, prints DIAG and FACE CHECK."""
import sys,re,os,tempfile
from playwright.sync_api import sync_playwright
from PIL import Image
B64=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rj-face.b64')).read().strip()
src,out=sys.argv[1],sys.argv[2]
t=open(src,encoding='utf-8').read()
if re.search(r'[\u2013\u2014]',t): print('DASH FOUND in',src)
t=t.replace('data:image/jpeg;base64,__FACE__','data:image/jpeg;base64,'+B64).replace('__FACE__',B64)
ok=re.search(r'<img[^>]*class="[^"]*(rj-face|face)[^"]*"[^>]*src="data:image/jpeg;base64,[A-Za-z0-9+/=]{1000,}"',t) or re.search(r'<img[^>]*src="data:image/jpeg;base64,[A-Za-z0-9+/=]{1000,}"[^>]*class="[^"]*(rj-face|face)',t)
print('FACE CHECK','PASS' if ok else 'FAIL')
tmp=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,dir=os.path.dirname(os.path.abspath(src)) or '.',encoding='utf-8');tmp.write(t);tmp.close()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2)
    pg.goto('file://'+tmp.name); pg.wait_for_timeout(600)
    info=pg.evaluate('''()=>{const r={over:[]};const c=document.querySelector('.content');if(c){r.contentScroll=c.scrollHeight;r.contentClient=c.clientHeight;const last=[...c.children].pop();if(last)r.lastBottom=Math.round(last.getBoundingClientRect().bottom);}
    const f=document.querySelector('.footer'); if(f) r.footerTop=Math.round(f.getBoundingClientRect().top);
    document.querySelectorAll('.hl').forEach(e=>{const w=e.getBoundingClientRect().width; if(w>984) r.over.push('hl '+Math.round(w))});
    document.querySelectorAll('body *').forEach(e=>{if(e.scrollWidth>e.clientWidth+2 && ['hidden','auto','scroll'].includes(getComputedStyle(e).overflowX)) r.over.push((e.className||e.tagName)+' x')});
    r.docH=document.documentElement.scrollHeight; return r}''')
    pg.screenshot(path=out+'_2x.png'); b.close()
os.unlink(tmp.name)
im=Image.open(out+'_2x.png').convert('RGB').resize((1080,1350),Image.LANCZOS)
im.save(out+'.jpg','JPEG',quality=90,optimize=True,subsampling=0)
im.resize((360,450),Image.LANCZOS).save(out+'-360.png'); im.resize((200,250),Image.LANCZOS).save(out+'-200.png')
os.unlink(out+'_2x.png')
print('DIAG',info)
