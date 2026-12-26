# men the matching program left as two: finds likely pairs after the first read.
#   doubles.py  -> source/shafii/read/doubles.txt (pairs to read by eye); answers go to read/doubles.json {"a-b":"same"|"different"}
import json,re,sys,os,glob,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'shafii'); sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from names import fold
O='source/shafii/out/'; R='source/shafii/read/'
E=json.load(open(O+'entries3.json',encoding='utf8')); P=json.load(open(O+'people2.json'))['people']
X={x['p']:x for f in glob.glob(R+'out/b*.json') for x in json.load(open(f,encoding='utf8'))}
gone={e for x in X.values() for e in x.get('not',[])}
F={}
for p,x in X.items():
    es=[i for i in P[p] if i not in gone]
    F[p]=dict(ch=[E[i]['ch'] for i in es if E[i]['ch']],ku={k for i in es for k in E[i]['ku'][:1]},ni={n for i in es for n in E[i]['ni'][:3]},d={c['y'] for c in x.get('died',[])},b={c['y'] for c in x.get('born',[])},
        bk={E[i]['b'] for i in es if not E[i]['ref'] and not E[i]['dayl']},ar=fold(x['ar']),cl=x.get('about',''))
pairs={}
def add(a,b,why): 
    if a!=b: pairs.setdefault((min(a,b),max(a,b)),why)
for p,x in X.items():
    if x.get('same'): add(p,x['same'],'reader')
for f in glob.glob(R+'out2/b*.json'):   # the second readers' word counts as much as the first's
    for x in json.load(open(f,encoding='utf8')):
        if x.get('same'): add(x['p'],x['same'],'reader')
SAID=''.join(open(f,encoding='utf8').read().replace('p','') if 'reports2' in f else open(f,encoding='utf8').read() for f in [R+'reports.md',*glob.glob(R+'reports2/*')])
for m in re.finditer(r'(?i:same man): ([^\n]*)',SAID.replace(' = ','=')):
    for g in re.findall(r'\d+(?:=\d+)+',m[1]):
        n=[int(v) for v in g.split('=')]
        for v in n[1:]: add(n[0],v,'reader')
near=lambda a,b,w=2:any(abs(x-y)<=w or abs(x-y)%100==0 and abs(x-y)<=100 or abs(x-y) in(10,20) for x in a for y in b)
def chain(a,b):
    """how many links of the two chains of names agree in order, allowing one to be left out"""
    best=0
    for x in a:
        for y in b:
            j=n=0
            for v in x[:5]:
                if v in y[j:j+2]: j=y.index(v,j)+1; n+=1
            best=max(best,n)
    return best
L=sorted(F); by=collections.defaultdict(list)
for p in L:
    for y in F[p]['d']: by[y].append(p)
for a in L:
    A=F[a]; C=set(L) if not A['d'] else {q for y in A['d'] for z in(*range(y-3,y+4),y-10,y+10,y-20,y+20,y-100,y+100) for q in by.get(z,[])}|{q for q in L if not F[q]['d']}
    for b in C:
        if b<=a or (a,b) in pairs: continue
        B=F[b]; n=chain(A['ch'],B['ch']); s=0
        s+=n*1.0+(1 if A['ku']&B['ku'] else 0)+min(2,len(A['ni']&B['ni']))*.8+(1.2 if A['ar']==B['ar'] else 0)
        if A['d']&B['d']: s+=1
        elif A['d'] and B['d']: s-=.4
        if A['b'] and B['b']: s+=1.2 if near(A['b'],B['b'],0) else -.8
        if len(A['bk']&B['bk']): s-=1.6*len(A['bk']&B['bk'])
        if s>=(3.4 if A['d'] and B['d'] else 4.2): add(a,b,round(s,1))
def head(p):
    o=''
    for i in [i for i in P[p] if i not in gone]:
        t=re.sub(r'\s+',' ',re.sub(r'PageV\d+P\d+|DIC_NIS\$|---',' ',E[i]['raw'])).split(); o+=f"  [{i}] {E[i]['b']}: {' '.join(t[:60])}\n"
    x=X[p]; f=lambda k:', '.join(str(v) for v in dict.fromkeys(c.get('y',c.get('city')) for c in x.get(k,[])))
    return f"{p} {x['name']} / {x.get('full','')} / born {f('born')} / passed {f('died')} / {f('homes')} / {x.get('about','')}\n"+o
if __name__=='__main__':
    print(len(X),'people',len(pairs),'pairs;',sum(v=='reader' for v in pairs.values()),'from readers')
    old=json.load(open(R+'doubles.json')) if os.path.exists(R+'doubles.json') else {}
    T=[(k,v) for k,v in sorted(pairs.items()) if f'{k[0]}-{k[1]}' not in old]
    open(R+'doubles.txt','w',encoding='utf8').write(''.join(f"=== {a}-{b}   ({w})\n{head(a)}{head(b)}\n" for (a,b),w in T if a in X and b in X)); print(len(T),'to read;',os.path.getsize(R+'doubles.txt')//1024,'KB')
    print(collections.Counter(v if v=='reader' else int(v) for v in pairs.values()))
