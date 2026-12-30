# $1,000 doubles to $2,000. Federal tax only. (basis, ordinary or LTCG)
g=1000; v=2000; ltcg={12:0,22:15}
for b in (12,22):
    print(b,{'Roth/529':v,'UTMA':v-g*ltcg[b]/100,'TA family':v-g*b/100,'TA others':v-v*b/100})
print('pro rata',10000/40000)
