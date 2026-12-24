import re
U='../2026-12-23-upload/h/'
c=open(U+'twtw-rer-car-insurance-lawsuit-8-rules-2026-12-23.html').read()
TB=c[c.index(':root{'):c.index('.headline{')]; TF=c[c.index('<footer'):]
r=open(U+'rj-rer-do-not-call-6-calls-2026-12-23.html').read()
RB=r[r.index(':root{'):r.index('</style>')] if '</style>' in r else r[r.index(':root{'):r.index('<body')]
RF=r[r.index('<footer'):]
X='''
.content{padding-bottom:0}
.headline .hl{display:block;white-space:nowrap}
.fr{font-size:24px;font-weight:500;color:#3f4a64;line-height:1.3;margin:0 0 14px}
.fr b{color:#293352}
.cd{background:#fff;border:1px solid #e5e2dc;border-radius:18px;box-shadow:0 1px 2px rgba(41,51,82,.05),0 12px 32px rgba(41,51,82,.07);overflow:hidden;flex:1 1 auto;display:flex;flex-direction:column;min-height:0}
.cd.fx{flex:0 0 auto}
.hd{background:#293352;color:#FAF9F7;font-size:17px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;padding:11px 22px;display:grid;column-gap:16px}
.rw{flex:1;display:grid;column-gap:16px;align-items:center;padding:7px 22px;border-top:1px solid #e5e2dc;font-size:22px;line-height:1.24;color:#3f4a64}
.rw b{color:#293352;font-weight:700}
.rw .k{font-family:Lora,serif;font-weight:700;font-size:27px;line-height:1.1;color:#293352}
.rw .v{font-family:Lora,serif;font-weight:700;font-size:30px;line-height:1.1;color:#293352}
.bl{color:#3e74b4!important}.rd{color:#A51C30!important}
.rw.hi{background:#efece7}.rw.b{background:#e3ecf5}.rw.r{background:#fcf2f3}
.n{width:42px;height:42px;border-radius:50%;background:#293352;color:#FAF9F7;font-family:Lora,serif;font-weight:700;font-size:23px;display:flex;align-items:center;justify-content:center}
.hero{flex:0 0 auto;background:#fff;border:1px solid #e5e2dc;border-radius:18px;box-shadow:0 2px 4px rgba(41,51,82,.06),0 22px 52px rgba(41,51,82,.10);padding:16px 28px;margin-bottom:14px;display:flex;align-items:center;gap:26px}
.hero .a{font-family:Lora,serif;font-weight:700;font-size:84px;line-height:1;color:#293352;white-space:nowrap}
.hero .w{font-size:26px;line-height:1.28;color:#3f4a64;font-weight:500}.hero .w b{color:#293352}
.pn{flex:0 0 auto;background:#293352;border-radius:14px;padding:15px 26px 17px;margin-top:14px}
.pn .l{font-size:16px;font-weight:700;color:#f0a9b4;letter-spacing:1.6px;text-transform:uppercase;margin-bottom:4px}
.pn .x{font-size:26px;font-weight:500;color:#FAF9F7;line-height:1.27}
.fn{flex:0 0 auto;font-size:15px;color:#5b6478;line-height:1.32;margin:10px 4px 8px}
.bar{height:26px;border-radius:0 6px 6px 0}
'''
RX='.content{padding:8px 44px 0}.fr{text-align:center}.fn{text-align:center}.pn{background:#293352}\n'
OUT={}
def H(sz,*l): return f'<h1 class="headline" style="font-family:Lora,serif;font-weight:700;color:#293352;font-size:{sz}px;line-height:1.05;letter-spacing:-1.4px;margin:0 0 10px;">'+''.join(f'<span class="hl">{x}</span>' for x in l)+'</h1>'
def tw(cid,f,title,mark,body,css=''):
    open('h/'+f+'.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{TB}{X}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div>\n<main class="content">{body}</main>\n{TF}'); OUT[cid]=('TW',f,title)
def rj(cid,f,title,pill,body,css=''):
    open('h/'+f+'.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{RB}{X}{RX}{css}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div>\n<main class="content"><span class="pill">{pill}</span>{body}</main>\n{RF}'); OUT[cid]=('RJ',f,title)
def T(cols,head,rows,cls=''):
    s=f'grid-template-columns:{cols}'
    return f'<div class="cd {cls}">'+(f'<div class="hd" style="{s}">'+''.join(f'<span>{x}</span>' for x in head)+'</div>' if head else '')+''.join(f'<div class="rw {k}" style="{s}">'+''.join(f'<div>{x}</div>' for x in q)+'</div>' for k,q in rows)+'</div>'
def N(items,cls=''): return T('42px 1fr',None,[('',(f'<div class="n">{i}</div>',x)) for i,x in enumerate(items,1)],cls)
fr=lambda x:f'<p class="fr">{x}</p>'
pn=lambda l,x:f'<div class="pn"><div class="l">{l}</div><div class="x">{x}</div></div>'
fn=lambda x:f'<p class="fn">{x}</p>'
hero=lambda a,w,st='':f'<div class="hero"><div class="a" style="{st}">{a}</div><div class="w">{w}</div></div>'
D='2026-12-24'
