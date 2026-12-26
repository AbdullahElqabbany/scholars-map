# how often each printed book gives a year of passing that stands alone against two or more others that agree with each other
import json,sys,re,collections
sys.path.insert(0,'build/shafii'); sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from names import years
O='build/source/shafii/out/'; E=json.load(open(O+'entries3.json',encoding='utf8')); P=json.load(open(O+'people2.json'))['people']
n=collections.Counter(); bad=collections.Counter(); kind=collections.defaultdict(collections.Counter)
for g in P:
    Y={}
    for i in g:
        ys=set(v for k,v,h in years(E[i]['raw']) if k=='d')
        if len(ys)==1: Y.setdefault(E[i]['b'],ys.pop())
    if len(Y)<3: continue
    c=collections.Counter(Y.values()).most_common()
    if c[0][1]<3 and not(c[0][1]>=2 and len(c)==2 and len(Y)==3): continue
    for b,y in Y.items():
        oth=collections.Counter(v for x,v in Y.items() if x!=b).most_common()
        if oth[0][1]>=2 and (len(oth)==1): n[b]+=1; bad[b]+=y!=oth[0][0]; 
        if oth[0][1]>=2 and len(oth)==1 and y!=oth[0][0]: d=abs(y-oth[0][0]); kind[b][d if d in(1,2,10,20,100) else 'other']+=1
for b in n: print(b,n[b],'compared',bad[b],'differ',round(100*bad[b]/n[b],1),'%',dict(kind[b]))
