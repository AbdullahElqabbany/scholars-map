# joins the entries of the seven books that speak of the same person -> source/shafii/out/people.json
import json,re,sys,os,math,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.stdout.reconfigure(encoding='utf8'); sys.path.insert(0,'shafii'); sys.dont_write_bytecode=True
from names import *
E=json.load(open('source/shafii/out/entries.json',encoding='utf8'))
for i,e in enumerate(E):
    e['i']=i; e.update(name(e)); y=years(e['raw']); e['d']=sorted({v for k,v,h in y if k=='d'}); e['by']=sorted({v for k,v,h in y if k=='b'})
    e['dayl']=e['sec'].startswith('الذيل'); e['ref']=e['b']=='mulaqqin' and bool(re.search('فصل في (الكن|كن|الأبن|الأنس)|^\\(?فصل الأبن',e['sub'])) or e['b']=='mulaqqin' and 429<=(e['num'] or 0)<=671 and not e['dayl']
df=collections.Counter(t for e in E for t in {*e['ch'],*e['ku'],*e['ni'],*e['lq']}); N=len(E)
idf=lambda t:math.log(N/(1+df[t]))
def chain(a,b):
    """how well two name chains agree, allowing one side to skip a generation"""
    if len(a)<2 or len(b)<2: return 0,0
    if a[0]!=b[0]: return -1,0
    i=j=1;s=idf(a[0]);hit=1;miss=0
    while i<len(a) and j<len(b):
        if a[i]==b[j]: s+=idf(a[i])+.8;hit+=1;i+=1;j+=1
        elif i+1<len(a) and a[i+1]==b[j]: i+=1;miss+=.5
        elif j+1<len(b) and a[i]==b[j+1]: j+=1;miss+=.5
        else: i+=1;j+=1;miss+=1
    return s-2.2*miss,hit
def near(a,b):
    if not a['d'] or not b['d']: return None
    return min(abs(x-y) for x in a['d'] for y in b['d'])
def score(a,b):
    s,h=chain(a['ch'],b['ch']); 
    if s==-1: return -9
    ku={*a['ku'][:2]}&{*b['ku'][:2]}; ni={*a['ni']}&{*b['ni']}; lq={*a['lq']}&{*b['lq']}
    if h==0:   # one side gives no chain: lean on the rest
        A=a if len(a['ch'])<2 else b; B=b if A is a else a; W=set(A['w']); s=sum(idf(x) for x in B['ch'][:2] if x in W)*.6
    s+=sum(idf(x) for x in ku)*.9+sum(min(idf(x),6) for x in ni)*.8+sum(idf(x) for x in lq)*.7
    d=near(a,b)
    if d is not None: s+= 6 if d==0 else 3.5 if d<=1 else 2 if d in(10,20) or d<=3 else -3 if d<=12 else -9 if d<=40 else -16
    if a['by'] and b['by']:
        q=min(abs(x-y) for x in a['by'] for y in b['by']); s+=4 if q==0 else -2 if q>5 else 0
    return s
idx=collections.defaultdict(set)
for e in E:
    keys=[('c',*e['ch'][:2])] if len(e['ch'])>1 else []
    keys+=[('k',k,n) for k in e['ku'][:2] for n in e['ni'][:5]]+[('l',k,n) for k in e['lq'][:1] for n in e['ni'][:5]]
    keys+=[('d',d,e['ch'][0]) for d in e['d'] if e['ch']]+[('kc',k,e['ch'][0]) for k in e['ku'][:2] if e['ch']]+[('dn',d,n) for d in e['d'] for n in e['ni'][:4]]
    for k in keys: idx[k].add(e['i'])
pair={}
for k,v in idx.items():
    if len(v)>220: continue
    v=sorted(v)
    for x in range(len(v)):
        for y in range(x+1,len(v)):
            if (v[x],v[y]) not in pair and (E[v[x]]['b']!=E[v[y]]['b'] or E[v[x]]['ref']!=E[v[y]]['ref']): pair[v[x],v[y]]=score(E[v[x]],E[v[y]])
good=sorted(((s,p) for p,s in pair.items() if s>=9),reverse=True)
par=list(range(len(E))); mem={i:[i] for i in par}
def find(x):
    while par[x]!=x: x=par[x]
    return x
maybe=[]
for s,(a,b) in good:
    x,y=find(a),find(b)
    if x==y: continue
    bx={E[i]['b'] for i in mem[x] if not E[i]['ref']}; by={E[i]['b'] for i in mem[y] if not E[i]['ref']}
    clash=bx&by
    # every pair across the two groups should agree, on the whole
    cross=[pair.get((min(i,j),max(i,j)),score(E[i],E[j])) for i in mem[x] for j in mem[y] if E[i]['b']!=E[j]['b']]
    avg=sum(cross)/len(cross) if cross else s
    sure=s>=14 or s>=10.5 and near(E[a],E[b])==0 and len(mem[x])+len(mem[y])<=8
    if clash or not sure or avg<8: maybe.append((round(s,1),a,b,sorted(clash),round(avg,1))); continue
    par[y]=x; mem[x]+=mem.pop(y)
G=sorted(mem.values(),key=lambda g:min((d for i in g for d in E[i]['d']),default=9999))
mb=[m for m in maybe if find(m[1])!=find(m[2])]
json.dump(dict(people=G,maybe=mb),open('source/shafii/out/people.json','w'),ensure_ascii=False)
json.dump(E,open('source/shafii/out/entries2.json','w',encoding='utf8'),ensure_ascii=False)
c=collections.Counter(len({E[i]['b'] for i in g}) for g in G); print(len(G),'groups; books per person',sorted(c.items()),'; unsure pairs',len(mb))
print('only cross references',sum(all(E[i]['ref'] for i in g) for g in G),'only in the dhayl',sum(all(E[i]['dayl'] for i in g) for g in G))
