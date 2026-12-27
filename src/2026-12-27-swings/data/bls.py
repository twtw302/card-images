import re,json,urllib.request,time,os,statistics as S
I={'SEFK01':'Apples','SEFK02':'Bananas','SEFK03':'Citrus fruit','SEFL01':'Potatoes','SEFL02':'Lettuce','SEFL03':'Tomatoes','SEFH':'Eggs','SEFF01':'Chicken','SEFF02':'Turkey & other poultry','SEFD02':'Ham','SEAA01':"Men's suits & outerwear",'SEAA02':"Men's underwear, swim",'SEAA03':"Men's shirts & sweaters",'SEAA04':"Men's pants & shorts",'SEAB01':"Boys' clothes",'SEAC01':"Women's outerwear",'SEAC02':"Women's dresses",'SEAC03':"Women's suits & separates",'SEAC04':"Women's underwear, swim",'SEAD01':"Girls' clothes",'SEAE01':"Men's footwear",'SEAE02':"Kids' footwear",'SEAE03':"Women's footwear",'SEAF01':"Baby clothes",'SEAG01':'Watches','SEAG02':'Jewelry','SEHH01':'Floor coverings','SEHH02':'Window coverings','SEHH03':'Other linens','SEHJ01':'Bedroom furniture','SEHJ02':'Living room, kitchen furn','SEHJ03':'Other furniture','SEHK01':'Major appliances','SEHK02':'Other appliances','SEHL01':'Clocks, lamps, decor','SEHL02':'Indoor plants & flowers','SEHL03':'Dishes & flatware','SEHL04':'Cookware & tableware','SEHM01':'Tools, hardware','SEHM02':'Outdoor equipment','SERA01':'TVs','SERE01':'Toys','SERC01':'Sports vehicles, bikes','SERC02':'Sports equipment','SEEE01':'Computers','SEEE04':'Phones & accessories','SETA01':'New vehicles','SETA02':'Used cars','SETB01':'Gasoline','SETG01':'Airline fares','SETA04':'Car rental','SETC01':'Tires','SEHB02':'Hotels','SEHE02':'Propane, firewood','SEHE01':'Fuel oil','SERE03':'Music instruments','SERD01':'Photo equipment'}
A={'APU0000711415':'Strawberries','APU0000706311':'Turkey, frozen whole','APU0000711311':'Navel oranges','APU0000711312':'Valencia oranges','APU0000711417':'Cherries','APU0000711413':'Grapes','APU0000711414':'Peaches','APU0000711411':'Grapefruit','APU0000712311':'Tomatoes AP','APU0000708111':'Eggs AP','APU0000704312':'Ham boneless'}
ids=['CUUR0000'+k for k in I]+list(A)
D={}
for l in open('cu.data.0.Current'):
    p=l.split('\t');k=p[0].strip()
    if re.match(r'CUUR0000SE[A-Z]{2}\d\d$|CUUR0000SE[A-Z]{2}$',k) and p[2]!='M13' and p[2][0]=='M' and p[3].strip() not in('-',''):D.setdefault(k,{})[p[1]+p[2][1:]]=float(p[3])
for l in open('ap.data.0.Current'):
    p=l.split('\t');k=p[0].strip()
    if k.startswith('APU0000') and p[2]!='M13' and p[3].strip() not in('-',''):D.setdefault(k,{})[p[1]+p[2][1:]]=float(p[3])
IT={l.split('\t')[0]:l.split('\t')[1] for l in open('cu.item')}
MN='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
out=[]
def sea(v,yrs):
    K=sorted(v);R={m:[] for m in range(12)};lows=[]
    for y in yrs:
        yr=[]
        for m in range(12):
            k=y*12+m;w=[]
            for d in range(-6,7):
                z='%d%02d'%((k+d)//12,(k+d)%12+1);w.append(v.get(z))
            c=v.get('%d%02d'%(y,m+1))
            if None in w or c is None:yr.append(None);continue
            t=(sum(w)-w[0]/2-w[12]/2)/12;yr.append(c/t-1);R[m].append(c/t-1)
        if None not in yr:lows.append(min(range(12),key=lambda m:yr[m]))
    return [100*S.mean(R[m]) if R[m] else None for m in range(12)],lows
if __name__=='__main__':
  Y=[2014,2015,2016,2017,2018,2019,2022,2023,2024]
  for s in [k for k in D if k[8:] in IT]+list(A):
    if s not in D:print('none',s);continue
    f,l=sea(D[s],Y)
    if None in f:print('gap',s,IT.get(s[8:],s),len(D[s]));continue
    o=sorted(range(12),key=lambda m:f[m])
    out.append((f[o[0]],(IT.get(s[8:]) or A[s])[:34],s,[(MN[m],round(f[m],1)) for m in o[:3]],(MN[o[-1]],round(f[o[-1]],1)),[MN[x] for x in l]))
  for x in sorted(out):print('%-35s %s low %s high %s | %s'%(x[1],x[2],x[3],x[4],' '.join(x[5])))
