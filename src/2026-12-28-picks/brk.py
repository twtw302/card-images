exec(open('base.py').read())
S={'Single':[12800,52025,109125,208325,264550,661375],'Married Filing Jointly':[25600,104050,218250,416650,529100,793650],'Married Filing Separately':[12800,52025,109125,208325,264550,396825],'Head of Household':[18250,69650,109100,208300,264550,661350]}
R=['10%','12%','22%','24%','32%','35%','37%']
m=lambda n:'$'+format(n,',')
def box(t):
    b=S[t];r=[f'$0 to {m(b[0])}']+[f'{m(b[i]+1)} to {m(b[i+1])}' for i in range(5)]+[f'Over {m(b[5])}']
    return f'<div class="cd" style="flex:1"><div style="background:#e9ecf3;border-bottom:3px solid {NV};padding:6px 20px;font-family:Lora;font-weight:700;font-size:26px;color:{NV};flex:0 0 auto">{t}</div>'+''.join(f'<div style="flex:1;display:grid;grid-template-columns:92px 1fr;align-items:center;padding:0 20px;border-top:1px solid #eeece7;font-size:22px;line-height:1.1;font-variant-numeric:tabular-nums"><b style="color:{BL}">{a}</b><b style="color:{NV};font-weight:600">{x}</b></div>' for a,x in zip(R,r))+'</div>'
k=list(S)
g='1fr 230px 230px'
sd=[('Single or married filing separately','$16,100','$16,600'),('Married filing jointly','$32,200','$33,200'),('Head of household','$24,150','$24,925'),('Extra at 65+, unmarried / per spouse','$2,050 / $1,650','$2,100 / $1,700')]
tax=.10*12800+.12*(52025-12800)+.22*(60000-52025);print(tax,60000-52025)
tw(P+'BRK','twtw-rer-2027-brackets-every-filing-status-2026-12-28','Your 2027 Federal Tax Brackets for Every Filing Status','TAXES',
H(62,'Your 2027 Federal Tax Brackets','for Every Filing Status')+fr('Find your status, then your <b>taxable income</b> for the year, after deductions.')+
''.join('<div style="flex:1;display:flex;gap:14px;min-height:0;margin-bottom:12px">'+box(k[i])+box(k[i+1])+'</div>' for i in(0,2))+
f'<div class="cd" style="flex:0 0 auto"><div style="display:grid;grid-template-columns:{g};background:{NV};color:#FAF9F7;font-weight:700;font-size:22px;padding:6px 20px"><span>Standard deduction</span><span>2026</span><span>2027</span></div>'+''.join(f'<div style="display:grid;grid-template-columns:{g};padding:4px 20px;border-top:1px solid #eeece7;font-size:22px;line-height:1.25"><span style="color:#3f4a64;white-space:nowrap">{a}</span><span style="color:#5b6478">{b}</span><b style="color:{NV}">{c}</b></div>' for a,b,c in sd)+'</div>'+
pn('The part most people miss','<b>A rate applies only to the dollars inside its bracket.</b> A single filer with $60,000 of taxable income pays $7,742, about 13%, not 22% of all of it.')+
fn('The separate senior deduction of up to $6,000 (2025 to 2028) is not shown. Sources: IRS Rev. Proc. 2026-35, secs. 3.01 and 3.15; Rev. Proc. 2025-32 for 2026. Checked Dec. 28, 2026.'),'.pn{padding:9px 24px 11px;margin-top:12px}.pn .x{font-size:22px}.fr{font-size:22px;margin-bottom:9px}.fn{font-size:14px;margin:7px 4px 4px}')
json.dump(OUT,open('out_brk.json','w'),indent=1)
