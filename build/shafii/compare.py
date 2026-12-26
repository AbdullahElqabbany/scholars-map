# puts the two separate reads side by side.   compare.py          -> source/shafii/read/agree.json and read/diff/dNN.txt, one file per judge
#                                             compare.py wait 93  -> the same, leaving out the people of in/b093.txt onwards, who are still being read. Lines already judged are never given out again
#                                             compare.py only 93  -> just those people, in new files after the ones already with the judges
#                                             compare.py sofar    -> read/sofar.json, a page to look at before the judges are done
#                                             compare.py settle   -> source/shafii/read/final.json, once the judges' answers are in read/verdict/dNN.json
import json,re,sys,os,glob,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'shafii'); sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from names import fold
from settle import weave
R='source/shafii/read/'; WORDS=9000
E=json.load(open('source/shafii/out/entries3.json',encoding='utf8')); P=json.load(open('source/shafii/out/people2.json'))['people']
ALIAS=json.load(open('shafii/alias.json',encoding='utf8')) if os.path.exists('shafii/alias.json') else {}   # two spellings of one town
def load(d):
    o={}
    for f in sorted(glob.glob(R+d+'/b*.json')):
        for x in json.load(open(f,encoding='utf8')):
            for k in('diedCity','homes','stays','seen'):
                for c in x.get(k,[]): c['city']=ALIAS.get(c['city'],c['city'])
            o[x['p']]=x
    return o
FACT=('about','how','by','month','day','week','night','spelled','worked')   # a slip is a reason, not a reading: either reader may note it
short=lambda c:' '.join(f"{k}={c[k]}" for k in('y','city','from','to','sure','about','how','by','month','day','week','spelled','worked','slip','byName') if c.get(k) not in(None,''))
def source(u,v):   # "al-Shirazi" and "Abu Ishaq al-Shirazi" are one source, and so are "'Abd al-Ghafir" and "'Abd al-Ghafir al-Farisi"
    u,v=(re.sub(r'^al-| and .*','',w).replace('al-','').split() for w in(u,v)); return u[-1:]==v[-1:] or set(u)<=set(v) or set(v)<=set(u)
def alike(x,y,split):
    """the same reading? The day, the source and the like only serve to choose between years, so they matter where the years differ"""
    if bool(x.get('about'))!=bool(y.get('about')): return False
    return not split or all(source(x['by'],y['by']) if k=='by' and x.get(k) and y.get(k) else x.get(k)==y.get(k) for k in FACT)
def years(a,b,k):
    """-> agreed claims, disputed [(reader, claim)]"""
    A={(c['e'],c['y']):c for c in a.get(k,[])}; B={(c['e'],c['y']):c for c in b.get(k,[])}; ok=[];no=[]; split=len({y for e,y in [*A,*B]})>1
    for key in dict.fromkeys([*A,*B]):
        x,y=A.get(key),B.get(key)
        if x and y and alike(x,y,split): ok.append({**y,**x,**({'slip':x.get('slip') or y.get('slip')} if x.get('slip') or y.get('slip') else {})})
        else: no+=[(w,c) for w,c in(('A',x),('B',y)) if c]
    return ok,no
def compare(a,b):
    ok={'p':a['p']}; no=[]
    for k in('born','died'): ok[k],d=years(a,b,k); no+=[(w,k,c) for w,c in d]
    pl=lambda x,k:list(dict.fromkeys(c['city'] for c in x.get(k,[])))
    for k in('diedCity','homes','seen'):
        A,B=pl(a,k),pl(b,k); both=[c for c in A if c in B]; one=[c for c in A+B if c not in both]
        cite=lambda c:[x for x in a.get(k,[])+b.get(k,[]) if x['city']==c]
        seen=set(); ok[k]=[]
        for c in both:
            for x in cite(c):
                if (c,x['e']) not in seen: seen.add((c,x['e'])); ok[k].append(x)
        if k=='homes':
            if [c for c in B if c in both]!=both: no+=[(w,'order',dict(city=' > '.join(pl(x,k)),e=x['homes'][0]['e'],q='')) for w,x in(('A',a),('B',b))]
            f={c:{x.get('from') for x in cite(c)}-{None} for c in both}
            no+=[('A' if x in a.get(k,[]) else 'B','homes',x) for c in both if len(f[c])>1 for x in cite(c) if x.get('from')]
        if k=='seen': one=[c for c in one if c not in pl(a,'homes')+pl(b,'homes')+[s['city'] for s in a.get('stays',[])+b.get('stays',[])] or c in pl(a,'seen') and c in pl(b,'homes') or c in pl(b,'seen') and c in pl(a,'homes')]
        no+=[(w,k,x) for w,r in(('A',a),('B',b)) for x in r.get(k,[]) if x['city'] in one]
    S=lambda x:{(s['city'],s['from']):s for s in x.get('stays',[])}; A,B=S(a),S(b); ok['stays']=[]
    for key in dict.fromkeys([*A,*B]):
        x,y=A.get(key),B.get(key)
        if x and y and (x.get('to'),bool(x.get('sure')),bool(x.get('about')))==(y.get('to'),bool(y.get('sure')),bool(y.get('about'))): ok['stays'].append(x)
        else: no+=[(w,'stays',c) for w,c in(('A',x),('B',y)) if c]
    kn=lambda x:{c['e']:c for c in x.get('knew',[])}; A,B=kn(a),kn(b); ok['knew']=[A[e] for e in A if e in B]
    no+=[('A','knew',A[e]) for e in A if e not in B]+[('B','knew',B[e]) for e in B if e not in A]
    f=lambda x:{fold(c['ar'])[-9:]:c for c in x.get('fiqh',[])}; A,B=f(a),f(b); ok['fiqh']=[A[k] for k in A if k in B]   # the rest stay out: they are not on the page yet
    na,nb=set(a.get('not',[])),set(b.get('not',[])); ok['not']=sorted(na&nb)
    no+=[('A' if e in na else 'B','not',dict(e=e,q='')) for e in sorted(na^nb)]
    for k in('name','ar','full','about','woman'):
        v=a.get(k) or b.get(k)
        if v: ok[k]=v
    if a.get('same') or b.get('same'): ok['same']=a.get('same') or b.get('same')
    key=lambda s:re.sub('[^a-z ]','',(s or '').lower().replace('al-','').replace('-',' ')).split()
    if fold(a['ar'])!=fold(b['ar']) and not set(key(a['name']))&set(key(b['name'])): no+=[(w,'name',dict(e=P[a['p']][0],q='',city=f"{x['name']} / {x['ar']}")) for w,x in(('A',a),('B',b))]
    return ok,no
def settle(A,B,AG,NO,V):
    """the agreed claims plus every differing one its judge let stand. V: {"812.3": "yes" | "no" | {what to change}}"""
    F=[];miss=[]
    for p in sorted(A):
        if p not in AG: miss.append((p,'read once')); continue
        x=AG[p]; pl=lambda r:list(dict.fromkeys(h['city'] for h in r.get('homes',[]))); way=pl(A[p])
        for j,(w,k,c) in enumerate(NO.get(p,[]),1):
            v=V.get(f'{p}.{j}')
            if v is None: miss.append(f'{p}.{j}'); continue
            if isinstance(v,dict): c={**c,**v}; c={a:b for a,b in c.items() if b is not None}; v='yes'
            if k=='order':
                if v=='yes': way=weave(c['city'].split(' > '),way)
            elif k=='name':
                if v=='yes': y=(A if w=='A' else B)[p]; x['name'],x['ar']=y['name'],y['ar']
            elif k=='not':
                if v=='yes': x['not']=sorted({*x['not'],c['e']})
            elif k=='homes' and any(h['city']==c['city'] and h['e']==c['e'] for h in x['homes']):   # only the year he moved was in question
                for h in x['homes']:
                    if h['city']==c['city'] and h['e']==c['e']: h.pop('from',None); h.update({'from':c['from']} if v=='yes' else {})
            elif v=='yes':
                key=lambda c:(c['e'],c.get('y'),c.get('city'),c.get('from'))
                if key(c) not in [key(o) for o in x.setdefault(k,[])]: x[k].append(c)
        way=weave(way,pl(B[p])); x['homes'].sort(key=lambda h:way.index(h['city']) if h['city'] in way else 99)
        no=set(x.get('not',[]))
        for k in('born','died','diedCity','homes','stays','seen','fiqh','knew'): x[k]=[c for c in x.get(k,[]) if c['e'] not in no]
        F.append(x)
    return F,miss
if __name__=='__main__':
    A,B=load('out'),load('out2'); both=[p for p in A if p in B]; AG={};NO={}; n=collections.Counter()
    for p in both:
        AG[p],d=compare(A[p],B[p]); n['agreed claims']+=sum(len(AG[p][k]) for k in('born','died','diedCity','homes','seen','stays'))
        if d: NO[p]=d; n.update(k for w,k,c in d)
    print(len(A),'read once',len(both),'twice;',len(NO),'people with a difference',dict(n))
    if sys.argv[1:]==['sofar']:   # a page to look at before the judges are done: what both agree on, then what either one read, the first read alone where there is no second
        V={f'{p}.{j}':'no' if k in('order','name') and w=='B' or k=='not' and w=='B' else 'yes' if w=='A' or not any(o=='A' and q==k and c2['e']==c['e'] for o,q,c2 in d) else 'no' for p,d in NO.items() for j,(w,k,c) in enumerate(d,1)}
        F,_=settle(A,B,AG,NO,V); have={x['p'] for x in F}; F+=[x for p,x in A.items() if p not in have]; json.dump(F,open(R+'sofar.json','w',encoding='utf8'),ensure_ascii=False); print(len(F),'people,',len(have),'of them read twice')
    elif sys.argv[1:]!=['settle']:
        json.dump(AG,open(R+'agree.json','w',encoding='utf8'),ensure_ascii=False); os.makedirs(R+'diff',exist_ok=True); os.makedirs(R+'verdict',exist_ok=True)
        SRC=''.join(open(f,encoding='utf8').read() for f in sorted(glob.glob(R+'in/b*.txt'))); T={int(m[1]):(m[2],m[3].strip()) for m in re.finditer(r'^--- \[(\d+)\] ([^\n]*)\n(.*?)(?=^---|^===|\Z)',SRC,re.M|re.S)}
        DONE={k for g in glob.glob(R+'verdict/d*.json') for k in json.load(open(g,encoding='utf8'))}; LAST=[int(re.search(r'd(\d+)',g)[1]) for g in glob.glob(R+'verdict/d*.json')]
        HOW=sys.argv[1] if len(sys.argv)>2 else ''; LATE={int(v) for g in glob.glob(R+'in/b*.txt') if HOW and int(os.path.basename(g)[1:4])>=int(sys.argv[2]) for v in re.findall(r'^=== (\d+)',open(g,encoding='utf8').read(),re.M)}
        if HOW=='only': LAST+=[int(os.path.basename(g)[1:-4]) for g in glob.glob(R+'diff/d*.txt')]
        cur='';w=0;f=max(LAST,default=0);first=f;ITEMS={}
        for g in glob.glob(R+'diff/d*.txt'):
            if int(os.path.basename(g)[1:-4])>f: os.remove(g)   # an earlier run's files, never judged
        def flush():
            global cur,w,f
            if cur: f+=1; open(R+f'diff/d{f:02d}.txt','w',encoding='utf8').write(cur); cur='';w=0
        for p,d in NO.items():
            for j,(x,k,c) in enumerate(d): ITEMS[f'{p}.{j+1}']=(x,k,c)
            if HOW and (p in LATE)==(HOW=='wait') or all(f'{p}.{j+1}' in DONE for j in range(len(d))): continue
            es=set(c['e'] for x,k,c in d) if all(k!='order' for x,k,c in d) else set(P[p])
            if any(k in('not',) for x,k,c in d): es=set(P[p])
            def part(e):   # the opening, and 45 words on each side of every quote in question; the whole entry where the question is who it is about
                w_=T[e][1].split(); Q=[c['q'].split() for x,k,c in d if c['e']==e and c.get('q')]; whole=any(k in('not','order') for x,k,c in d) or len(w_)<150
                if whole: return T[e][1]
                on=set(range(30))
                for q in Q: on|={i for a in range(len(w_)) if w_[a:a+len(q)]==q for i in range(a-45,a+len(q)+45)}
                r=[];last_=-1
                for i in sorted(i for i in on if 0<=i<len(w_)): r+=['[...]']*(i!=last_+1)+[w_[i]]; last_=i
                return ' '.join(r)
            s=f"=== {p}  {A[p]['name']} / {A[p]['ar']}\n"+''.join(f'--- [{e}] {T[e][0]}\n{part(e)}\n' for e in P[p] if e in es and e in T)+'DIFFERENCES\n'
            for j,(x,k,c) in enumerate(d): s+=f"{j+1}. {x} {k} [{c['e']}] {short(c)}"+(f" say=\"{c['say']}\" en=\"{c['en']}\"" if k=='stays' else '')+(f" «{c['q']}»" if c.get('q') else '')+'\n'
            m=len(s.split())
            if w+m>WORDS: flush()
            cur+=s+'\n'; w+=m
        flush(); json.dump(ITEMS,open(R+'items.json','w',encoding='utf8'),ensure_ascii=False); print(f-first,'files for judges, from',first+1)
    else:
        V={k:v for f in sorted(glob.glob(R+'verdict/d*.json')) for k,v in json.load(open(f,encoding='utf8')).items()}
        F,miss=settle(A,B,AG,NO,V); json.dump(F,open(R+'final.json','w',encoding='utf8'),ensure_ascii=False); print(len(F),'people settled;',len(miss),'still open',miss[:20])
