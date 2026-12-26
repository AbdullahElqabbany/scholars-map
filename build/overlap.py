# finds scholars who are on both lists. overlap.json holds the answer, read by eye: {"hadith number": [Shafi'i number, name there, name here]}
import json,os,re,sys,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=['shafii']; sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from names import fold
A=json.load(open('source/index.json',encoding='utf8'))['p']; B=json.load(open('source/shafii/index.json',encoding='utf8'))['p']
flat=lambda s:re.sub(r"[^a-z ]",'',s.lower().replace('-',' ')).split(); STOP={'al','ibn','abu','imam','the','abi','bin','bint','umm','ad','din','abd','qadi','elder','younger'}
tok=lambda p:{w for w in flat(p['n'])+flat(p['u']) if w not in STOP}; nm=lambda p:{w for w in flat(p['n']) if w not in STOP}
by=collections.defaultdict(list)
for p in B: by[p['d']].append(p)
sure={};ask=[]
for a in A:
    C=[]
    for y in range(a['d']-3,a['d']+4):
        for b in by[y]:
            t=tok(a)&tok(b); n=nm(a)&nm(b); s=len(t)+1.5*len(n)+3*(fold(a['a'])==fold(b['a']))-.8*abs(a['d']-b['d'])+(1 if a['b'] and a['b']==b['b'] else 0)+(1 if a['s'][-1][0]==b['s'][-1][0] else 0)
            if n or len(t)>1 or fold(a['a'])==fold(b['a']): C.append((s,b,t))
    C.sort(key=lambda c:-c[0])
    if not C: continue
    s,b,t=C[0]; gap=s-(C[1][0] if len(C)>1 else 0)
    if s>=6 and gap>=2 and len(t)>1: sure[a['i']]=b['i']
    elif s>=3: ask.append((a,b,s))
if __name__=='__main__':
    print(len(A),'hadith',len(B),"shafi'i; sure",len(sure),'to look at',len(ask))
    f=lambda p:f"{p['n']} | {p['u'][:44]} | {p['b'] or ''}-{p['d']} {p['s'][-1][0]}"
    for a,b,s in ask: print(a['i'],b['i'],'%.1f'%s,f(a),'##',f(b))
    json.dump(sure,open('source/overlap_sure.json','w'))
    dup=[k for k,v in collections.Counter(sure.values()).items() if v>1]; print('two to one:',dup)
