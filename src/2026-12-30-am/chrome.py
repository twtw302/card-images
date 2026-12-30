F='<img class="rj-face" src="data:image/jpeg;base64,__FACE__" alt="">'
DIS='<div class="footer-disclaimer">Educational content. Not individualized financial, tax, legal, or investment advice.</div></footer></div></body></html>'
V=":root{--navy:#293352;--red:#A51C30;--cream:#FAF9F7;--slate:#5b6478;--ink-soft:#3f4a64;--hairline:#e5e2dc;--wash:#e9ecf3;--warm:#efece7;--bluet:#e3ecf5;--blue:#3e74b4;--bluefill:#4E84C4;--red-tint:#fcf2f3;--font-display:'Lora',Georgia,serif;--font-body:'Poppins',system-ui,sans-serif}*{margin:0;padding:0;box-sizing:border-box}\nbody{width:1080px;height:1350px;background:var(--cream);font-family:var(--font-body);-webkit-font-smoothing:antialiased}\n.rj-face{width:58px;height:58px;border-radius:50%;object-fit:cover;flex-shrink:0;box-shadow:0 0 0 2px var(--cream),0 0 0 3px var(--hairline)}\n.footer::before{content:'';width:72px;height:1px;background:var(--hairline);margin-bottom:6px}\n"
TWB=V+""".container{height:100%;display:flex;flex-direction:column;overflow:hidden;border:8px solid var(--navy);background:radial-gradient(circle at 90% 2%,rgba(41,51,82,0.09),transparent 380px),radial-gradient(circle at 2% 100%,rgba(41,51,82,0.07),transparent 400px),linear-gradient(180deg,#fbfaf8 0%,var(--cream) 100%)}
.top-bar,.footer{flex-shrink:0}
.content{flex:1;min-height:0;padding:24px 48px 0 48px;display:flex;flex-direction:column}
.top-bar{background:linear-gradient(180deg,#2d3859 0%,var(--navy) 100%);padding:19px 52px;display:flex;justify-content:space-between;align-items:center}
.top-bar-brand{font-family:var(--font-display);font-size:28px;font-weight:700;color:var(--cream)}
.top-bar-hashtag{font-size:18px;font-weight:700;color:#9aa2b5;text-transform:uppercase;letter-spacing:3.5px}
.footer{margin-top:auto;padding:6px 52px 14px 52px;display:flex;flex-direction:column;align-items:center;gap:4px}
.footer-main{display:flex;align-items:center;gap:20px}
.footer-text{font-size:24px;font-weight:600;color:var(--navy)}
.footer-div{color:var(--slate);font-size:22px}
.footer-text sup{font-size:55%}
.footer-disclaimer{font-size:13px;color:#8a8f9c;text-align:center}
.headline{font-family:var(--font-display);font-size:70px;font-weight:700;color:var(--navy);line-height:1.02;letter-spacing:-1.8px;margin:0 0 8px -2px}
.headline .hl{display:block;white-space:nowrap}
.framing{font-size:24px;color:var(--ink-soft);line-height:1.3;margin-bottom:14px}.framing b{color:var(--navy)}
"""
BB=""".card{background:#fff;border:1px solid var(--hairline);border-radius:14px;box-shadow:0 1px 2px rgba(41,51,82,0.05),0 8px 22px rgba(41,51,82,0.06)}
.lbl{font-size:15px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase}
.pan{background:linear-gradient(180deg,#2f3a5c,var(--navy));border-radius:16px;padding:13px 22px;color:var(--cream)}
.fn{font-size:14px;color:var(--slate);line-height:1.3;margin:6px 2px 6px}
"""
RJB=V+""".container{height:100%;display:flex;flex-direction:column;overflow:hidden;border:8px solid var(--red);background:radial-gradient(circle at 88% 4%,rgba(41,51,82,0.06),transparent 320px),radial-gradient(circle at 4% 98%,rgba(165,28,48,0.035),transparent 340px),linear-gradient(180deg,#fbfaf8 0%,var(--cream) 100%)}
.masthead{flex-shrink:0;background:linear-gradient(180deg,#af2236 0%,var(--red) 100%);padding:15px 52px;display:flex;justify-content:space-between;align-items:center}
.masthead-name{font-family:var(--font-display);font-size:26px;font-weight:700;color:var(--cream)}.masthead-name sup{font-size:55%}
.masthead-slogan{font-size:17px;font-weight:700;color:#f0c9ce;text-transform:uppercase;letter-spacing:3.5px}
.content{flex:1;min-height:0;display:flex;flex-direction:column}
.pill{align-self:center;font-size:15px;font-weight:700;letter-spacing:2px;color:var(--navy);background:var(--wash);border-radius:99px;padding:4px 16px;margin:2px 0 4px;text-transform:uppercase}
.headline{font-family:var(--font-display);font-weight:700;color:var(--navy);line-height:1.04;text-align:center}.headline .hl{display:block;white-space:nowrap}
.framing{font-size:22px;font-weight:500;color:var(--ink-soft);text-align:center;letter-spacing:-0.2px}
.src{font-size:14px;color:var(--slate);line-height:1.35;text-align:center;margin-bottom:4px}
.footer{flex-shrink:0;margin-top:auto;padding:6px 52px 13px 52px;display:flex;flex-direction:column;align-items:center;gap:4px}
.footer-main{display:flex;align-items:center;gap:18px}.footer-text{font-size:23px;font-weight:600;color:var(--navy)}.footer-disclaimer{font-size:13px;color:#8a8f9c;line-height:1.25;text-align:center}
"""
hl=lambda *a:'<h1 class="headline">'+''.join(f'<span class="hl">{x}</span>' for x in a)+'</h1>'
def tw(title,mark,css,body): return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{TWB}{css}</style></head><body><div class="container"><div class="top-bar"><span class="top-bar-brand">The Ways To Wealth</span><span class="top-bar-hashtag">{mark}</span></div>\n<main class="content">{body}</main>\n<footer class="footer"><div class="footer-main">{F}<span class="footer-text">thewaystowealth.com</span><span class="footer-div">|</span><span class="footer-text">R.J. Weiss, CFP<sup>&reg;</sup></span></div>\n{DIS}'
def rj(title,pill,css,body): return f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>{RJB}{css}</style></head><body><div class="container"><div class="masthead"><span class="masthead-name">R.J. Weiss, CFP<sup>&reg;</sup></span><span class="masthead-slogan">1% Smarter Every Day</span></div><main class="content"><span class="pill">{pill}</span>{body}</main><footer class="footer"><div class="footer-main">{F}<span class="footer-text">thewaystowealth.com</span></div>{DIS}'
