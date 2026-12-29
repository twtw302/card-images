"""Raise table and body text to the largest size up to 22px that still fits; writes back to h/."""
import glob,os,sys
from playwright.sync_api import sync_playwright
B="""(T)=>{const s=[];for(const e of document.querySelectorAll('main *')){if(e.closest('.fn,.src'))continue;const own=[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim());if(!own)continue;const f=parseFloat(getComputedStyle(e).fontSize);if(f>=17.5&&f<T)s.push(e)}for(const e of s)e.style.fontSize=T+'px';return s.length}"""
M="""()=>{const m=document.querySelector('main');let bad=[];if(m.scrollHeight>m.clientHeight)bad.push('ov');for(const e of m.querySelectorAll('*')){const cs=getComputedStyle(e);if(cs.display!='inline'&&e.clientWidth>0&&e.scrollWidth>e.clientWidth+1)bad.push('W'+(e.scrollWidth-e.clientWidth)+e.textContent.slice(0,15));if(cs.overflow=='hidden'&&e.scrollHeight>e.clientHeight+1)bad.push('V'+(e.scrollHeight-e.clientHeight));if(cs.display=='grid'||cs.display=='flex'){for(const c of e.children){if(c.getBoundingClientRect().bottom>e.getBoundingClientRect().bottom+1.5&&cs.flexDirection!='column')bad.push('R')}}}return bad}"""
fs=sys.argv[1:] or sorted(glob.glob('h/*.html'))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1350})
    for f in fs:
        base=None
        pg.goto('file://'+os.path.abspath(f)); base=pg.evaluate(M)
        for T in (22,21.5,21,20.5,20,19.5,19,18.5):
            pg.goto('file://'+os.path.abspath(f)); n=pg.evaluate(B,T); r=pg.evaluate(M)
            if len(r)<=len(base): break
        else: T=0
        if T and n: open(f,'w').write('<!DOCTYPE html>'+pg.evaluate("document.documentElement.outerHTML"))
        print(os.path.basename(f)[:48],T,n,base[:3])
