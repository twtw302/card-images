def run(P=400000,rent=2300,g=.035,rg=.03,inv=.07,r=.0715,own=.025,down=.2,close=.03,sell=.06):
    L=P*(1-down);i=r/12;pmt=L*i/(1-(1+i)**-360);m=(1+inv)**(1/12)-1
    R=P*(down+close);B=0.;bal=L;out={}
    for k in range(360):
        y=k//12;v=P*(1+g)**y;o=pmt+v*own/12;t=rent*(1+rg)**y
        R*=1+m;B*=1+m
        if o>t:R+=o-t
        else:B+=t-o
        bal=bal*(1+i)-pmt
        if k==0:out['m']=(pmt,o,t)
        if (k+1)%12==0:
            v2=P*(1+g)**(y+1);out[y+1]=(v2*(1-sell)-max(bal,0)+B,R)
    return out
if __name__=='__main__':
    for g in (.03,.04,.05):
        for rent in (2300,2600):
            o=run(g=g,rent=rent);print(g,rent,[round(x) for x in o['m']],{y:tuple(round(x/1000) for x in o[y]) for y in (5,10,20,30)},next((y for y in range(1,31) if o[y][0]>o[y][1]),None))
