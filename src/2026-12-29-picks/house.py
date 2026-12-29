import csv,json,openpyxl,collections
W=collections.defaultdict(list)
for r in csv.DictReader(open('/home/claude/b1229/pmms.csv')):
    try: W[int(r['date'].split('/')[2])].append(float(r['pmms30']))
    except: pass
rate={y:sum(v)/len(v) for y,v in W.items()}
P={}
for r in csv.reader(open('../2026-12-27-swings/data/house.csv')):
    try:P.setdefault(int(r[0][:4]),[]).append(float(r[1]))
    except: pass
P={y:sum(v)/len(v) for y,v in P.items()}
ws=openpyxl.load_workbook('/home/claude/b1229/h5.xlsx',data_only=True)
inc={}
for s in ws:
    rows=list(s.iter_rows(values_only=True))
    json.dump([[str(c) for c in r[:14]] for r in rows[:75]],open('h5dump.json','w'))
def need(p,r):
    L=p*.8;i=r/1200;pm=L*i/(1-(1+i)**-360);return pm,pm*12/.28
print({y:(round(rate[y],2),round(P.get(y,0)),round(need(P[y],round(rate[y],2))[1])) for y in (1972,1981,1990,2000,2012,2021,2023,2025) if y in P})
print(max(P),need(411800,7.21))
