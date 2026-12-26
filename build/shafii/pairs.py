# the matches link.py was not sure of -> source/shafii/link/p1..p4.txt, to be read by eye
import json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.stdout.reconfigure(encoding='utf8')
O='source/shafii/out/'; E=json.load(open(O+'entries2.json',encoding='utf8')); J=json.load(open(O+'people.json')); P=J['people']
g={i:k for k,v in enumerate(P) for i in v}; best={}
for s,a,b,c,v in J['maybe']:
    k=tuple(sorted((g[a],g[b])))
    if k[0]!=k[1] and s>best.get(k,(-9,))[0]: best[k]=(s,a,b)
def short(i):
    e=E[i]; t=re.sub(r'\s+',' ',re.sub(r'PageV\d+P\d+|DIC_NIS\$','',e['raw'])).strip(); w=t.split(); s=' '.join(w[:42]); r=' '.join(w[42:])
    m=[x[0] for x in re.finditer(r'(?:\S+ ){0,3}(?:توف[يى]|مات|مولده|ولد|تفقه على)(?: \S+){1,11}',r)][:4]
    return f"  [{i}] {e['b']}: {s}"+(' ... '+' ... '.join(m) if m else '')
L=sorted(best.items(),key=lambda x:min(x[0])); n=len(L); N=4
for q in range(N):
    part=L[q*n//N:(q+1)*n//N]
    with open(f'source/shafii/link/p{q+1}.txt','w',encoding='utf8') as f:
        for (x,y),(s,a,b) in part:
            f.write(f'=== {x}-{y}\nA\n'+'\n'.join(short(i) for i in sorted(P[x],key=lambda i:i!=a)[:3])+'\nB\n'+'\n'.join(short(i) for i in sorted(P[y],key=lambda i:i!=b)[:3])+'\n')
    print(q+1,len(part),os.path.getsize(f'source/shafii/link/p{q+1}.txt'))
