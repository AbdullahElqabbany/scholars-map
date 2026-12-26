# undated cities put into a scholar's journey.
#   journeys.py files     -> source/shafii/read/journey/in/jNN.txt, one file per reader
#   journeys.py check jNN -> what is wrong with that reader's answers
#   journeys.py join      -> journeys.json (people placed by hand earlier are kept)
#   the same for the hadith list: files h, check hNN, join h -> build/journeys.json
import json,re,sys,os,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path[:0]=['shafii','.']; sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
J='source/shafii/read/journey/'; WORDS=11500; TOP=80
H=any(a[0]=='h' for a in sys.argv[2:3]); LET='h' if H else 'j'
if H:
    E={e['i']:dict(b='Tadhkirat al-Huffaz',raw=re.sub(r'~:\w+:|[\[\]]',' ',e['text']),ref=0) for e in json.load(open('source/entries.json',encoding='utf8'))}; P={i:[i] for i in E}
    I=json.load(open('source/index.json',encoding='utf8')); S={x['i']:dict(seen=[],homes=x.get('homes',[]),stays=x.get('stays',[])) for x in json.load(open('scholars.json',encoding='utf8'))}; HAND={}
    for x in S.values():
        for k in('homes','stays'): x[k]=[dict(c,e=None,q=c.get('q') or '') for c in x[k]]
else:
  E=json.load(open('source/shafii/out/entries3.json',encoding='utf8')); P=json.load(open('source/shafii/out/people2.json'))['people']
  I=json.load(open('source/shafii/index.json',encoding='utf8')); S={x['p']:x for x in json.load(open('source/shafii/read/sofar.json',encoding='utf8'))}; HAND=json.load(open('shafii/journeys.json',encoding='utf8'))
cl=lambda s:re.sub(r'\s+',' ',re.sub(r'PageV\d+P\d+|DIC_NIS\$|---',' ',s)).strip()
def cut(t,quotes,cap):
    w=t.split()
    if len(w)<=cap: return t
    on=set(range(40))
    for q in quotes:
        q=q.split()
        for a in range(len(w)):
            if w[a:a+len(q)]==q: on|=set(range(max(0,a-110),min(len(w),a+len(q)+140)))
    for m,x in enumerate(w):   # and wherever the text moves him or gives a length of time
        if re.match('و?ف?(رحل|سافر|عاد|رجع|انتقل|قدم|أقام|اقام|جاور|سكن|استوطن|ولي|خرج|دخل|توجه|سنين|أعوام|مدة)$',x) and len(on)<cap: on|=set(range(max(0,m-18),min(len(w),m+25)))
    out=[];last=-1
    for k in sorted(on): out+=['[...]']*(k!=last+1)+[w[k]]; last=k
    return ' '.join(out)
def files():
    todo={} if H else {x['p']:x['cities'] for x in json.load(open('shafii/journeys_todo.json',encoding='utf8'))}; M={p['i']:p for p in I['p']}
    for p in sorted((p for p in I['p'] if p.get('v')),key=lambda p:-p['w'])[:9999 if H else TOP]: todo.setdefault(p['i'],list(p['v']))
    os.makedirs(J+'in',exist_ok=True); os.makedirs(J+'out',exist_ok=True); cur='';n=f=0
    for p,c in sorted(todo.items()):
        if p not in M or str(p) in HAND: continue
        m,x=M[p],S[p]; v=[k for k in dict.fromkeys(c+list(m.get('v',[]))) if k not in {s[0] for s in m['s']}]
        if not v: continue
        s=f"=== {p}  {m['n']} / {m['a']}   born {m['b'] or 'not known'}, passed away {m['d']}\nON THE MAP NOW: "+'; '.join(f"{a} {b} to {z-1}{'' if sure else ' (estimate)'}" for a,b,z,sure,*_ in m['s'])+f"\nTO PLACE: {', '.join(v)}\n"
        for e in x and P[p]:
            if e in x.get('not',[]) or E[e]['ref']: continue
            q=[cl(k['q']) for l in('seen','homes','stays') for k in x.get(l,[]) if k['e']==e]; t=cl(E[e]['raw'])
            s+=f"--- [{e}] {E[e]['b']}\n{cut(t,q,700 if H or any(k['e']==e for k in x.get('seen',[])) else 260)}\n"
        k=len(s.split())
        if n+k>WORDS and cur: f+=1; open(J+f'in/{LET}{f:02d}.txt','w',encoding='utf8').write(cur); cur='';n=0
        cur+=s+'\n'; n+=k
    f+=1; open(J+f'in/{LET}{f:02d}.txt','w',encoding='utf8').write(cur); print(f,'files')
def check(n):
    from cities import CITY; from extra import EXTRA; from towns import TOWNS as TOWN
    A=json.load(open(J+f'out/{n}.json',encoding='utf8')); src=open(J+f'in/{n}.txt',encoding='utf8').read(); bad=[]; M={p['i']:p for p in I['p']}
    H={int(m[1]):[c.strip() for c in m[2].split(',')] for m in re.finditer(r'^=== (\d+) .*?^TO PLACE: ([^\n]*)',src,re.M|re.S)}
    if set(H)!={x['p'] for x in A}: bad.append(('people differ',sorted(set(H)^{x['p'] for x in A})))
    for x in A:
        p=x['p']; m=M[p]; g=set(P[p]); D=[(s[0],s[1],s[2]-1) for s in m['s'] if s[3]]; L=x.get('stays',[])
        done={s['city'] for s in L}|set(x.get('leave',{}))
        if set(H.get(p,[]))-done: bad.append((p,'neither placed nor left',sorted(set(H[p])-done)))
        for a,b in zip(L,L[1:]):
            if a['from']>b['from']: bad.append((p,'not in order of years',a['from'],b['from']))
        for s in L:
            a,z=s.get('from'),s.get('to') or s.get('from')
            if s.get('e') not in g: bad.append((p,'entry',s.get('e'))); continue
            for k in('q','q2'):
                if (k=='q' or s.get(k)) and cl(s.get(k,'')) not in cl(E[s['e']]['raw']) or k=='q' and len(s['q'].split())<2: bad.append((p,'QUOTE NOT FOUND',s['e'],s.get(k)))
            if not all(s.get(k) for k in('say','en','note','from')): bad.append((p,'incomplete',s['city'])); continue
            if not (m['b'] or m['d']-90)<=a<=z<=m['d']: bad.append((p,'outside his life',s['city'],a,z))
            if len(s['say'].split())>18: bad.append((p,'say too long',len(s['say'].split())))
            for c,b,y in D:
                if c!=s['city'] and b<y and b<a<y and not s.get('over'): bad.append((p,f'{s["city"]} {a} to {z} falls inside the dated stay in {c} {b} to {y}'))
                if c!=s['city'] and b==y and a<=b<=z and not s.get('over'): bad.append((p,f'{s["city"]} {a} to {z} covers the dated year {b} in {c}'))
            if s['city'] not in CITY and s['city'] not in EXTRA and s['city'] not in TOWN: bad.append((p,'town key not known',s['city']))
            if re.search("\u2013|\u2014|n't\\b|\\bdied\\b|\\bkilled\\b",s['say']+s['en']+s['note']): bad.append((p,'wording',s['city']))
    print(n,len(A),'people',sum(len(x.get('stays',[])) for x in A),'stays placed',sum(len(x.get('leave',{})) for x in A),'left; BAD',len(bad)); [print('  ',b) for b in bad[:50]]
def join():
    O={k:v for k,v in HAND.items() if k=='641'}
    for f in sorted(glob.glob(J+f'out/{LET}*.json')):
        for x in json.load(open(f,encoding='utf8')):
            if x.get('stays') and str(x['p']) not in O: O[str(x['p'])]=[{'city':s['city'],'from':s['from'],**({'to':s['to']} if s.get('to') else {}),'about':True,'sure':False,**{k:s[k] for k in('e','q','q2','say','en','note') if s.get(k)}} for s in x['stays']]
    json.dump(O,open('journeys.json' if H else 'shafii/journeys.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(O),'people',sum(map(len,O.values())),'stays')
if __name__=='__main__': dict(files=files,join=join).get(sys.argv[1],lambda:check(sys.argv[2]))()
