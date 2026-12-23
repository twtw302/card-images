import glob,os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for f in sorted(glob.glob('h/*.html')):
        pg.goto('file://'+os.path.abspath(f)); pg.wait_for_timeout(250)
        print(os.path.basename(f)[:46],pg.evaluate("()=>[[...document.querySelectorAll('.cd,.ug,.ct')].map(e=>e.scrollHeight-e.clientHeight),[...document.querySelectorAll('.hl')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return Math.round(r.getBoundingClientRect().right)}),[...document.querySelectorAll('.rw,.u,.q')].filter(e=>e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1).length]"))
