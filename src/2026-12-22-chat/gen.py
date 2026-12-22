import json,html
TWCSS=open('twcss.txt').read(); RJCSS=open('rjcss.txt').read()
E=html.escape
FOOT_TW='<footer class="footer"><div class="footer-main"><img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt=""><span class="footer-text">thewaystowealth.com</span><span class="footer-div">|</span><span class="footer-text">R.J. Weiss, CFP<sup>&reg;</sup></span></div>\n<div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer>'
FOOT_RJ='<footer class="footer"><div class="footer-main"><img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt=""><span class="footer-text">thewaystowealth.com</span></div><div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer>'
TWX='''.headline{font-size:%(hs)dpx;margin-bottom:8px}
.th,.row{display:grid;grid-template-columns:40px 1fr %(rw)dpx;gap:0 16px;padding:0 22px;align-items:center}
.th .r{text-align:right}
.row{border-top:1px solid var(--hairline);padding-top:%(rp)dpx;padding-bottom:%(rp)dpx}
.th + .row{border-top:none}
.n{width:36px;height:36px;font-size:19px}
.item{font-size:25px;font-weight:700;color:var(--navy);line-height:1.15}
.note{font-size:%(ns)dpx;font-weight:500;color:var(--ink-soft);line-height:1.24;margin-top:2px}
.note b{color:var(--navy)}
.lim{font-family:var(--font-display);font-weight:700;font-size:%(vs)dpx;color:var(--navy);text-align:right;line-height:1.05}
.lim.no{color:var(--red)}.lim.yes{color:var(--blue-text)}
'''
def tw(c):
    rows=''.join('<div class="row"><span class="n">%d</span><div><div class="item">%s</div><div class="note">%s</div></div><div class="lim %s">%s</div></div>'%(i+1,r[0],r[1],r[3] if len(r)>3 else '',r[2]) for i,r in enumerate(c['rows']))
    css=TWCSS+TWX%dict(hs=c.get('hs',58),rw=c.get('rw',150),rp=c.get('rp',10),vs=c.get('vs',30),ns=c.get('ns',21))+c.get('xcss','')
    hl=''.join('<span class="hl">%s</span>'%h for h in c['hl'])
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{E(c['title'])}</title><style>{css}</style></head>
<body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{c['topic']}</span></div>
<main class="content"><h1 class="headline">{hl}</h1>
<p class="framing">{c['framing']}</p>
<div class="card"><div class="th"><span>#</span><span>{c['h1']}</span><span class="r">{c['h2']}</span></div>{rows}</div>
<p class="fn">{c['fn']}</p>
<div class="takeaway"><div class="takeaway-label">{c['tl']}</div><div class="takeaway-text">{c['tt']}</div></div></main>
{FOOT_TW}</div></body></html>'''
def rj(c):
    st=''.join('<div class="st"><div class="k">%d</div><div><div class="tt">%s</div><div class="td">%s</div></div></div>'%(i+1,s[0],s[1]) for i,s in enumerate(c['steps']))
    css=c.get('xcss','')+RJCSS+'\n.st{padding:%dpx 0}.tt{font-size:%dpx}.td{font-size:%dpx}.headline{font-size:%dpx}'%(c.get('sp',14),c.get('ts',26),c.get('ds',21),c.get('hs',56))
    hl=''.join('<span class="hl">%s</span>'%h for h in c['hl'])
    hero=c.get('hero')
    herohtml=f'<div class="hero"><div class="n">{hero[0]}</div><div><div class="lab">{hero[1]}</div><div class="t">{hero[2]}</div></div></div>' if hero else ''
    rel=c.get('relief'); relhtml=f'<div class="relief"><div class="l">{rel[0]}</div><div class="x">{rel[1]}</div></div>' if rel else ''
    top=herohtml if c.get('herotop') else ''
    bot='' if c.get('herotop') else herohtml
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>{E(c['title'])}</title>
<style>{css}</style></head><body><div class="container">
<div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>
<main class="content">
<div class="pill">{c['pill']}</div>
<h1 class="headline">{hl}</h1>{top}
<div class="steps">{st}</div>{bot}{relhtml}
<p class="src">{c['src']}</p>
</main>
{FOOT_RJ}
</div></body></html>'''
def mx(c):
    cols=c['cols']; n=len(cols)
    css=TWCSS+""".headline{font-size:%dpx;margin-bottom:8px}.framing{font-size:%dpx}
.g{display:grid;grid-template-columns:%s;}
.g>div{padding:%dpx 16px;border-top:1px solid var(--hairline);font-size:%dpx;line-height:1.24;color:var(--ink-soft);font-weight:500;display:flex;flex-direction:column;justify-content:center}
.g>.hd{background:var(--navy);color:var(--cream);font-weight:700;font-size:21px;border-top:none;padding:12px 16px;line-height:1.15}
.g>.lb{font-weight:700;color:var(--navy);background:#f3f5f9;font-size:%dpx}
.g>div+div:not(.lb){border-left:1px solid var(--hairline)}
.g b{color:var(--navy)}.big{font-family:var(--font-display);font-weight:700;font-size:%dpx;color:var(--navy);line-height:1.08}.big.no{color:var(--red)}.big.yes{color:var(--blue-text)}
"""%(c['hs'],c.get('fs',24),c['grid'],c.get('rp',11),c.get('ns',21),c.get('ls',21),c.get('bs',32))+c.get('xcss','')
    cells=''.join('<div class="hd">%s</div>'%x for x in ['']+cols)
    for r in c['rows']:
        cells+='<div class="lb">%s</div>'%r[0]+''.join('<div><span>%s</span></div>'%x for x in r[1:])
    hl=''.join('<span class="hl">%s</span>'%h for h in c['hl'])
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{E(c['title'])}</title><style>{css}</style></head>
<body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{c['topic']}</span></div>
<main class="content"><h1 class="headline">{hl}</h1><p class="framing">{c['framing']}</p>
<div class="card g">{cells}</div><p class="fn">{c['fn']}</p>
<div class="takeaway"><div class="takeaway-label">{c['tl']}</div><div class="takeaway-text">{c['tt']}</div></div></main>
{FOOT_TW}</div></body></html>'''
def rj2(c):
    css=RJCSS+c.get('xcss','')+'.headline{font-size:%dpx}'%c['hs']
    hl=''.join('<span class="hl">%s</span>'%h for h in c['hl'])
    col=lambda k,t,s,its,m:f'<div class="col {k}-col"><div class="ch {k}">{t}<small>{s}</small></div>'+''.join(f'<div class="it"><span class="mk">{m}</span><span>{i}</span></div>' for i in its)+'</div>'
    h=c['hero'];r=c['relief']
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{E(c['title'])}</title><style>{css}</style></head><body><div class="container">
<div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>
<main class="content"><div class="pill">{c['pill']}</div><h1 class="headline">{hl}</h1>
<div class="two">{col('yes',*c['gain'],'+')}{col('no',*c['lose'],'&minus;')}</div>
<div class="keep"><div class="sub">{c['keep'][0]}</div><div class="kg">{''.join('<div>'+k+'</div>' for k in c['keep'][1])}</div></div>
<div class="hero"><div class="n">{h[0]}</div><div><div class="lab">{h[1]}</div><div class="t">{h[2]}</div></div></div>
<div class="relief"><div class="l">{r[0]}</div><div class="x">{r[1]}</div></div>
<p class="src">{c['src']}</p></main>{FOOT_RJ}</div></body></html>'''
def mxr(c):
    h=mx(dict(c,topic='')) ; body=h.split('<main class="content">')[1].split('</main>')[0]
    css=h.split('<style>')[1].split('</style>')[0]
    tw=TWCSS; css=css.replace(TWCSS,'')
    base=[l for l in TWCSS.split('\n') if l.startswith(('.framing','.card','.fn','.takeaway'))]
    css=RJCSS+'\n'+'\n'.join(base)+css+'\n.headline{text-align:center;margin-left:0}.framing{text-align:center}.g>.hd{background:var(--red)}'
    pill=f'<div class="pill">{c["pill"]}</div>' if c.get('pill') else '<div style="height:18px"></div>'
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{E(c['title'])}</title><style>{css}</style></head><body><div class="container">
<div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>
<main class="content">{pill}{body}</main>{FOOT_RJ}</div></body></html>'''
def brands(c):
    css=RJCSS+c['xcss']+'.headline{font-size:%dpx}'%c['hs']
    col=lambda L:'<div class="bc">'+''.join(f'<div class="bx"><div class="bh">{t}<span>{len(n)}</span></div><div class="bl">'+''.join(f'<div>{x}</div>' for x in n)+'</div></div>' for t,n in L)+'</div>'
    hl=''.join('<span class="hl">%s</span>'%h for h in c['hl'])
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{E(c['title'])}</title><style>{css}</style></head><body><div class="container">
<div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>
<main class="content"><div style="height:16px"></div><h1 class="headline">{hl}</h1><p class="fr">{c['framing']}</p><div class="bg">{col(c['L'])}{col(c['R'])}</div>
<div class="relief" style="margin-top:12px"><div class="l">{c['tl']}</div><div class="x">{c['tt']}</div></div><p class="src">{c['fn']}</p></main>{FOOT_RJ}</div></body></html>'''
import sys
cards=json.load(open(sys.argv[1]))
for k,c in cards.items():
    open(k+'.html','w').write({'TW':tw,'RJ':rj,'MX':mx,'RJ2':rj2,'MXR':mxr,'BR':brands}[c['page']](c))
    print(k)
