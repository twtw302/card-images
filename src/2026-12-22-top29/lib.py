import re
S='/home/claude/card-images/src/2026-12-22-b/'
t=open(S+'twtw-rer-salt-cap-2027-every-income-2026-12-22.html').read()
TB=t[t.index(':root{'):t.index('.takeaway-text{')]+'.takeaway-text{font-size:24px;font-weight:500;color:var(--navy);line-height:1.28}\n'
TF=t[t.index('<footer'):]
r=open(S+'rj-rer-paycheck-8-things-2027-2026-12-22.html').read()
RB=r[r.index(':root{'):r.index('.headline{font-size:62px')]; RF=r[r.index('<footer'):]
D='-2026-12-22'
X='''
.b{color:var(--navy);font-weight:700}.red{color:#A51C30!important}.blu{color:#3e74b4!important}
.gt{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 10px 26px rgba(41,51,82,.07);overflow:hidden;flex-shrink:0;margin-bottom:12px}
.gr{display:grid;align-items:center;border-top:1px solid #ebe8e2;padding:0 16px;column-gap:12px;font-size:22px;color:var(--ink-soft);line-height:1.2}
.gr:first-child{border-top:none}.gr:nth-child(even){background:#f7f8fb}
.gr.hd{background:#293352!important;color:#FAF9F7;font-size:15px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase}
.gr.hd .num,.gr.hd div{font-size:15px!important;font-weight:700}
.gr.sec{background:#e9ecf3!important;color:#293352;font-size:15px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase}
.num{text-align:right;font-variant-numeric:tabular-nums;font-weight:700;white-space:nowrap}
.nm{color:#293352;font-weight:600}
.lo{font-family:var(--font-display);font-weight:700;color:#293352}
.pay{background:#293352;border-radius:14px;padding:14px 24px;color:#fff;font-size:26px;line-height:1.28;margin-bottom:10px;flex-shrink:0}.pay .l{font-size:15px;font-weight:700;letter-spacing:2px;color:#aab2c8;text-transform:uppercase;margin-bottom:2px}
.tk{background:#efece7;border-left:5px solid #293352;border-radius:12px;padding:11px 20px;margin-bottom:10px;font-size:24px;line-height:1.28;color:#293352;font-weight:500;flex-shrink:0}.tk .l{font-size:15px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase}
.sr{font-size:15px;color:#5b6478;line-height:1.35;margin-bottom:4px;flex-shrink:0}
.c2{display:grid;grid-template-columns:1fr 1fr;gap:14px;flex-shrink:0}
'''
def tw(name,title,mark,css,body):
    open(f'h/twtw-rer-{name}{D}.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{TB}{X}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div>\n<main class="content">{body}</main>\n{TF}')
def rj(name,title,css,body):
    open(f'h/rj-rer-{name}{D}.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{RB}{X}.sr{{text-align:center}}{css}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>\n<main class="content">{body}</main>\n{RF}')
def H(*l,s=None): return f'<h1 class="headline"'+(f' style="font-size:{s}px"' if s else '')+'>'+''.join(f'<span class="hl">{x}</span>' for x in l)+'</h1>'
def pill(x): return f'<span class="pill">{x}</span>'
def fr(x): return f'<p class="framing">{x}</p>'
def row(cols,cells,h=None,k=''):
    st=f'grid-template-columns:{cols};'+(f'height:{h}px;' if h else 'padding-top:9px;padding-bottom:9px;')
    return f'<div class="gr {k}" style="{st}">'+''.join(c if c.startswith('<div') else f'<div>{c}</div>' for c in cells)+'</div>'
def n(x,k=''): return f'<div class="num {k}">{x}</div>'
def nm(x,k=''): return f'<div class="nm {k}">{x}</div>'
def gt(*r): return '<div class="gt">'+''.join(r)+'</div>'
def sec(x,h=32): return row('1fr',[x],h,'sec')
def pay(l,x): return f'<div class="pay"><div class="l">{l}</div>{x}</div>'
def tk(l,x): return f'<div class="tk"><div class="l">{l}</div>{x}</div>'
def sr(x): return f'<p class="sr">{x}</p>'
