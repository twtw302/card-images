exec(open('head.py').read())
import json
P='TW-20261228-RER-';S='TW-20261228-SLT-';J='RJ-20261228-RER-';JS='RJ-20261228-SLT-'
sec=lambda x,n='',c='#e9ecf3',t='#293352':f'<div style="background:{c};color:{t};font-size:17px;font-weight:700;letter-spacing:1px;text-transform:uppercase;padding:7px 22px;flex:0 0 auto;display:flex;justify-content:space-between;align-items:baseline"><span>{x}</span><span style="font-size:15px;font-weight:600;letter-spacing:0;text-transform:none">{n}</span></div>'
def rows(cols,rs): return ''.join(f'<div class="rw {k}" style="grid-template-columns:{cols}">'+''.join(f'<div>{x}</div>' for x in q)+'</div>' for k,q in rs)
hd=lambda cols,h,sz=16:f'<div class="hd" style="grid-template-columns:{cols};font-size:{sz}px">'+''.join(f'<span>{x}</span>' for x in h)+'</div>'
cd=lambda x,st='':f'<div class="cd" style="{st}">{x}</div>'
chip=lambda t,c,f='#FAF9F7',s=20:f'<span style="display:inline-block;background:{c};color:{f};font-weight:700;font-size:{s}px;border-radius:99px;padding:4px 14px;white-space:nowrap">{t}</span>'
v=lambda t,s='',sz=30,c='':f'<b class="v {c}" style="font-size:{sz}px">{t}</b>'+(f'<br>{s}' if s else '')
BL,RD,NV='#3e74b4','#A51C30','#293352'
warm=lambda l,x:f'<div style="flex:0 0 auto;background:#efece7;border-left:5px solid #293352;border-radius:12px;padding:12px 22px;margin-top:12px"><div style="font-size:16px;font-weight:700;letter-spacing:1.4px;color:#293352;text-transform:uppercase">{l}</div><div style="font-size:23px;line-height:1.3;color:#3f4a64;font-weight:500">{x}</div></div>'
