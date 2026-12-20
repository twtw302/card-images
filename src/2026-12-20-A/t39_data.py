# T39 data: Damodaran histretSP.xls (updated 2026-01-01), sheet "Returns by year".
# Real (after-inflation) annual returns, cols 21-27; nominal cols 1-7. Window 1972-2025 (54 years).
import pandas as pd, sys
df=pd.read_excel(sys.argv[1] if len(sys.argv)>1 else 'work/histret.xls','Returns by year',header=None)
df=df.iloc[20:]; df=df[pd.to_numeric(df[0],errors='coerce').notna()]; df[0]=df[0].astype(int)
w=df[(df[0]>=1972)&(df[0]<=2025)]
print('years',len(w),w[0].min(),w[0].max())
names={1:'S&P 500',3:'3-month T-bill',4:'10-yr Treasury',5:'Baa corp bond',6:'Real estate',7:'Gold'}
print('infl cum', (1+w[20].astype(float)).prod())
for c,n in names.items():
    r=w[c+20].astype(float); nom=w[c].astype(float)
    g=(1+r).prod(); cagr=g**(1/len(r))-1
    gn=(1+nom).prod()
    i=r.idxmin(); j=nom.idxmin()
    print(f"{n:16s} real $1->{g:7.2f} real CAGR {cagr*100:5.2f}% | nominal $1->{gn:8.2f} | worst real {w.loc[i,0]} {r[i]*100:6.1f}% | worst nominal {w.loc[j,0]} {nom[j]*100:6.1f}% | neg real yrs {(r<0).sum()}")
