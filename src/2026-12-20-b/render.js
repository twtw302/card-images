const { chromium } = require('playwright');
(async () => {
  const [,, inp, out] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + require('path').resolve(inp));
  await p.evaluate(() => document.fonts.ready);
  const diag = await p.evaluate(() => {
    const r = {};
    const c = document.querySelector('.content'); r.contentScroll = c.scrollHeight; r.contentClient = c.clientHeight;
    const f = document.querySelector('.footer').getBoundingClientRect(); r.footerTop = Math.round(f.top);
    const kids = [...c.children]; const last = kids[kids.length-1].getBoundingClientRect(); r.lastBottom = Math.round(last.bottom);
    r.hl = [...document.querySelectorAll('.hl')].map(h => Math.round(h.getBoundingClientRect().width));
    r.hlMax = c.clientWidth - 0;
    const over = []; document.querySelectorAll('body *').forEach(e => { if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible') over.push(e.className); });
    r.overflowX = over.slice(0,5);
    const txt = document.body.innerText; r.dash = /[\u2013\u2014]/.test(txt);
    let minFs = 99; document.querySelectorAll('body *').forEach(e => { if (e.children.length === 0 && e.innerText && e.innerText.trim()) { const fs = parseFloat(getComputedStyle(e).fontSize); if (fs < minFs) minFs = fs; } });
    r.minFont = minFs;
    return r;
  });
  console.log(JSON.stringify(diag));
  await p.screenshot({ path: out });
  await b.close();
})();
