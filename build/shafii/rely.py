# how often each printed book gives a year of passing away that stands alone against two or more others that agree with each other.
#   rely.py [first]   from read/final.json, or from the first read alone
import json,sys,os,glob,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.stdout.reconfigure(encoding='utf8')
R='source/shafii/read/'; E=json.load(open('source/shafii/out/entries3.json',encoding='utf8'))
L=[x for f in sorted(glob.glob(R+'out/b*.json')) for x in json.load(open(f,encoding='utf8'))] if sys.argv[1:]==['first'] else json.load(open(R+'final.json',encoding='utf8'))
n=collections.Counter(); alone=collections.Counter(); by=collections.defaultdict(collections.Counter)
for x in L:
    Y=collections.defaultdict(set)   # what each author states himself
    for c in x.get('died',[]):
        if not c.get('about') and c.get('how') not in('other','rejects'): Y[E[c['e']]['b']].add(c['y'])
    Y={b:y.pop() for b,y in Y.items() if len(y)==1}
    for b,y in Y.items():
        o={v for k,v in Y.items() if k!=b}
        if len(Y)>2 and len(o)==1: n[b]+=1; alone[b]+=y not in o; by[b][abs(y-min(o))]+=y not in o
for b in sorted(n,key=lambda b:alone[b]/n[b]): print(f"{b:9} compared {n[b]:4}  alone {alone[b]:3}  {100*alone[b]/n[b]:.1f}%  off by",dict((k,v) for k,v in by[b].most_common(6) if v))
