import glob,os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for f in sorted(glob.glob('h/*.html')):
        g.goto('file://'+os.path.abspath(f));g.wait_for_timeout(300)
        print(os.path.basename(f)[:45],g.evaluate("()=>[...document.querySelectorAll('.cd,.cd *')].filter(e=>e.scrollHeight>e.clientHeight+2&&e.clientHeight>0&&getComputedStyle(e).display!='inline'||e.getBoundingClientRect().bottom>e.closest('.cd').getBoundingClientRect().bottom+2||e.getBoundingClientRect().right>e.parentElement.getBoundingClientRect().right+2).slice(0,3).map(e=>[e.className||e.tagName,e.scrollHeight-e.clientHeight,e.textContent.slice(0,25)])"),g.evaluate("()=>[...document.querySelectorAll('.hl')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return Math.round(r.getBoundingClientRect().width)})"))
    b.close()
