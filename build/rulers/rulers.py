# table.py + shapes.json -> rulers.json for the page
import json,sys,math
W=sys.argv[1]; g={}; exec(open(W+'/table.py',encoding='utf8').read(),g); T={**g['WEST'],**g['EAST']}; SH=json.load(open(W+'/shapes.json',encoding='utf8'))
def ok(L,C,h):
    a,b=C*math.cos(math.radians(h)),C*math.sin(math.radians(h)); l,m,s=(L+.3963377774*a+.2158037573*b)**3,(L-.1055613458*a-.0638541728*b)**3,(L-.0894841775*a-1.291485548*b)**3
    f=lambda x:round(255*max(0,min(1,12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055)))
    return '#%02x%02x%02x'%(f(4.0767416621*l-3.3077115913*m+.2309699292*s),f(-1.2684380046*l+2.6097574011*m-.3413193965*s),f(-.0041960863*l-.7034186147*m+1.707614701*s))
TINT=dict(clay=ok(.915,.026,20),peach=ok(.925,.036,70),yellow=ok(.94,.044,104),green=ok(.918,.032,145),lilac=ok(.91,.024,300))
# colours: two states that ever touch never share one, and a state that follows another in the same place should not either
near=[tuple(x) for x in json.load(open(W+'/near.json'))]+[('sicily','ifriqiyah'),('granada','far-maghrib'),('andalus','far-maghrib'),('filastin','hijaz'),('yemen','hijaz')]
tl={k:[(int(x[1:]),x[0]) for x in v[1].split()] for k,v in T.items()}
who=lambda u,y:next((k for f,k in reversed(tl[u]) if f<=y),'-')
hard,soft={},{}
for y in range(11,743):
    for a,b in near:
        if a in tl and b in tl:
            p,q=who(a,y),who(b,y)
            if p!=q and '-' not in(p,q): k=tuple(sorted((p,q))); hard[k]=hard.get(k,0)+1
for u in tl:
    for (f,a),(z,b) in zip(tl[u],tl[u][1:]):
        if '-' not in(a,b) and a!=b: k=tuple(sorted((a,b))); soft[k]=soft.get(k,0)+1
import random
random.seed(7); KS=list(g['NAMES']); HS=list(TINT); FIX=dict(A='green',U='peach',C='peach')
def cost(h): return sum(1000+n for (a,b),n in hard.items() if h[a]==h[b])+sum(40*n for (a,b),n in soft.items() if h[a]==h[b])
best=None
for _ in range(60):
    h={k:FIX.get(k) or random.choice([x for x in HS if x!='green']) for k in KS}; c=cost(h); better=True
    while better:
        better=False
        for k in KS:
            if k in FIX: continue
            for x in HS:
                if x=='green' and k not in 'kaVW': continue
                o=h[k]; h[k]=x; n=cost(h)
                if n<c: c=n; better=True
                else: h[k]=o
    if best is None or c<best[0]: best=(c,dict(h))
HUE=best[1]; print('cost',best[0],'clashes',[(g['NAMES'][a],g['NAMES'][b],n) for (a,b),n in hard.items() if HUE[a]==HUE[b]],'follow-ons',[(a,b) for a,b in soft if HUE[a]==HUE[b]])
t={k:[[int(x[1:]),'' if x[0]=='-' else x[0]] for x in v[1].split()] for k,v in T.items()}
assert set(t)<=set(SH),set(t)-set(SH)
json.dump(dict(n=g['NAMES'],c={k:TINT[v] for k,v in HUE.items()},t=t,u={k:SH[k] for k in t}),open(W+'/rulers.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':')); print(TINT)
# neighbours that would wear the same tint in some year
import re
