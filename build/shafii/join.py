# applies the answers in source/shafii/link/r*.json (read by eye) and split.json (wrong joins) to people.json -> people2.json
import json,re,sys,os,glob,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.stdout.reconfigure(encoding='utf8')
O='source/shafii/out/'; W='source/shafii/link/'; E=json.load(open(O+'entries2.json',encoding='utf8')); P=json.load(open(O+'people.json'))['people']
for f in glob.glob(W+'p?.txt'):   # the numbers in the answers must still mean the same groups
    for x,y,a,b in re.findall(r'=== (\d+)-(\d+)\nA\n(.*?)\nB\n(.*?)\n(?=$|===)',open(f,encoding='utf8').read()+'\n',re.S):
        for k,t in((int(x),a),(int(y),b)): assert {int(i) for i in re.findall(r'^  \[(\d+)\]',t,re.M)}<=set(P[k]),(f,x,y)
R={}
for f in sorted(glob.glob(W+'r?.json')): R.update({k:v for k,v in json.load(open(f,encoding='utf8')).items() if not k.endswith('why')})
S=json.load(open(W+'split.json',encoding='utf8')) if os.path.exists(W+'split.json') else {}   # {"entry": other entry it belongs with, or null for on its own}
par=list(range(len(P)))
def fd(x):
    while par[x]!=x: x=par[x]
    return x
no=[tuple(map(int,k.split('-'))) for k,v in R.items() if v=='different']
for k,v in R.items():
    if v!='same': continue
    x,y=map(fd,map(int,k.split('-')))
    if x!=y: par[y]=x
clash=[(a,b) for a,b in no if fd(a)==fd(b)]
G=collections.defaultdict(list)
for k,g in enumerate(P): G[fd(k)]+=g
G={k:set(v) for k,v in G.items()}
for e,to in S.items():
    e=int(e); src=next(k for k,v in G.items() if e in v); G[src].discard(e)
    if to is None: G['s%d'%e]={e}
    else: G[next(k for k,v in G.items() if to in v)].add(e)
G=[sorted(v) for v in G.values() if v]
# second biographies printed without a heading: (entry they are glued to, words their first line starts with, an entry of the same man elsewhere or None)
sys.path.insert(0,'shafii'); sys.dont_write_bytecode=True
from names import name,years
PG=re.compile(r'PageV(\d+)P(\d+)'); CUT=json.load(open(W+'cut.json',encoding='utf8')) if os.path.exists(W+'cut.json') else []
for i,st,to in CUT:
    e=E[i]; m=re.search(r'(?:^|\n)\W*'+re.escape(st),e['raw']); assert m,(i,st)
    a,b=e['raw'][:m.start()],e['raw'][m.start():].strip(); q=PG.search(b); n=dict(e,i=len(E),raw=b,num=None,after=e['num'],p=[int(q[1]),int(q[2])] if q else e['pl'])
    l=PG.findall(a); e['raw']=a.strip(); 
    if not l or e['raw'].endswith('P%s'%l[-1][1])==False: e['pl']=n['p']
    for x in(e,n): x.update(name(x)); y=years(x['raw']); x['d']=sorted({v for k,v,h in y if k=='d'}); x['by']=sorted({v for k,v,h in y if k=='b'})
    E.append(n); c0=sorted(n['i'] for n in E[-1:])
    g=next((g for g in G if to in g),None) if to is not None else None
    if g: g.append(n['i'])
    else: G.append([n['i']])
json.dump(E,open(O+'entries3.json','w',encoding='utf8'),ensure_ascii=False)
key=lambda g:min((d for i in g for d in E[i]['d'][:1]),default=9999); G.sort(key=lambda g:(key(g),g[0]))
json.dump(dict(people=G),open(O+'people2.json','w'))
c=collections.Counter(len({E[i]['b'] for i in g}) for g in G)
print(collections.Counter(R.values()),'->',len(G),'people; books per person',sorted(c.items()),'; same and different at once:',clash)
two=[g for g in G if any(sum(E[i]['b']==b and not E[i]['ref'] and not E[i]['dayl'] for i in g)>1 for b in('subki','kathir','isnawi','shuhba','salah'))]
print('two full entries of one book in a group:',len(two)); 
for g in two[:25]: print('  ',[(i,E[i]['b'],E[i]['num'],E[i]['d'],E[i]['raw'][:45].replace('\n',' ')) for i in g if E[i]['b'] in('subki','kathir','isnawi','shuhba','salah')])
