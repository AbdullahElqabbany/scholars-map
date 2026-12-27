# scholars.json + years.json + the five Imams -> source/index.json (goes into the page) and ../detail.json (loaded on the first tap)
import json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8'); sys.path.insert(0,'.')
XY=json.load(open('coords.json',encoding='utf8'))
from cities import CITY
from extra import EXTRA,DROP,BIG,ALIAS
from share import share
E=json.load(open('source/entries.json',encoding='utf8')); TX={e['i']:e for e in E}
FIVE={199:'malik',354:'shafii',438:'ahmad',578:'bukhari',613:'muslim'}
H=json.load(open('five.json',encoding='utf8'))
T0,NEXT=11,{}
for a,b in zip(E,E[1:]): NEXT[a['i']]=b['i']
MK=re.compile(r'PageV(\d+)P(\d+)'); JUNK=re.compile(r'PageV\d+P\d+|~:\w+:|[\[\]]')
def page(i,q):
    """volume and page of a quote: the page marker sits at the end of its page, so it is the next marker after the quote"""
    t=TX[i]['text']; keep=[];ix=[];last=' ';n=0
    skip=[False]*len(t)
    for m in JUNK.finditer(t): skip[m.start():m.end()]=[True]*(m.end()-m.start())
    for k,c in enumerate(t):
        if skip[k]: continue
        c=' ' if c.isspace() else c
        if c==' ' and last==' ': continue
        keep.append(c); ix.append(k); last=c
    s=''.join(keep); p=s.find(re.sub(r'\s+',' ',q).strip()); assert p>=0,(i,q)
    k=ix[p]; j=i
    while True:
        m=MK.search(TX[j]['text'],k)
        if m: return f'Tadhkirat al-Huffaz, vol. {int(m[1])}, p. {int(m[2])}'
        j=NEXT.get(j); k=0
        if not j: return 'Tadhkirat al-Huffaz, last page'
Q=lambda i,q:[dict(ar=q,at=page(i,q))] if q else []
miss={}
INSIDE={'region:sham':{'damascus','hims','aleppo','jerusalem','ramlah','gaza','asqalan','caesarea','tiberias','beirut','tripoli-sham','balabakk','karak-nuh','darayya','hawran','manbij','qinnasrin','massisah','tarsus','adhanah','antioch','hadath','jabalah','hamah'},
 'region:yemen':{'sanaa','aden','zabid','janad'},'region:yaman':{'sanaa','aden','zabid','janad'},'region:iraq':{'kufah','basrah','baghdad','wasit','samarra','mosul','madain','ukbara'},'region:hijaz':{'makkah','madinah','taif'},
 'region:khurasan':{'nishapur','marw','herat','balkh','tus','sarakhs','nasa','bushanj','isfarayin','abiward'},'region:andalus':{'cordoba','seville','valencia','zaragoza','elvira','denia','murcia'},
 'region:jazirah':{'harran','raqqah','ruha','mosul','nasibin'},'region:maghrib':{'qayrawan','fez','marrakesh','ceuta','sijilmasa'}}
YOUNG=re.compile('ولد|مولد|نشأ|منشأ|ومنشؤه|منشؤه')   # born in, grew up in: the years before he is counted
at=lambda k:EXTRA[k][2] if k in EXTRA else XY.get(k,(0,0))
LATE=re.compile('[آا]خر عمره|أواخر عمره|بأخرة|بآخرة')
def place(k):
    if k in XY or k in EXTRA: return True
    miss[k]=miss.get(k,0)+1; return False
# cities founded after the map begins, with the year usually given; an estimate never puts anyone there before it
FOUNDED=dict(basrah=14,kufah=17,fustat=21,qayrawan=50,wasit=83,ramlah=96,hashimiyyah=132,sijilmasa=140,baghdad=145,fez=172,murcia=210,samarra=221,mahdiyyah=303,zahra=325,almeria=344,cairo=358,marrakesh=454,hillah=495)
BOOK=dict(siyar="Siyar A'lam al-Nubala'",ti='Tarikh al-Islam',tb='Tarikh Baghdad',tadh='Tadhkirat al-Huffaz')
ORDER={}   # number: {year: towns}, where the towns of one year came in another order than the book names them
YEARS={y['i']:y for y in json.load(open('years.json',encoding='utf8'))}   # the year found in another book
CITE=json.load(open('cites.json',encoding='utf8'))   # sentences from elsewhere for homes and stays the entry does not name, made by cites.py
def cited(i,c,a):   # those for city c in a stop that starts in year a; a key can carry years: basrah@215-
    return [dict(x) for k,v in CITE.get(str(i),{}).items() for m in [re.fullmatch(r'([^@]+)(?:@(\d*)-(\d*))?',k)] if m[1]==c and int(m[2] or 0)<=a<=int(m[3] or 9999) for x in v]
JOURNEY=json.load(open('journeys.json',encoding='utf8')) if os.path.exists('journeys.json') else {}   # stays the book puts in order without a year
P=[];DET={};EV=[];left=[]
for _ in (0,):
    for e in json.load(open('scholars.json',encoding='utf8')):
        i=e['i']; Y=YEARS.get(i)
        e['stays']=[*e.get('stays',[]),*JOURNEY.get(str(i),[])]
        for x in [*e.get('homes',[]),*e.get('stays',[])]: x['city']=ALIAS.get(x['city'],x['city'])
        e['seen']=[ALIAS.get(k,k) for k in e.get('seen',[])]; e['diedCity']=ALIAS.get(e.get('diedCity'),e.get('diedCity'))
        if Y: e['died']=Y['died']; e['diedQ']=None; e['diedNote']=Y.get('note',''); e['diedAbout']=Y.get('approx',False)
        d=e.get('died')
        if i in FIVE or i in DROP: continue
        if not d: left.append((i,e['name'],'no year')); continue
        b=e.get('born'); co=bool(e.get('companion')); n=e['name']
        homes=[h for h in e.get('homes',[]) if place(h['city'])]; 
        cities={h['city'] for h in homes if not h['city'].startswith('region:')}
        homes=[h for h in homes if not (h['city'].startswith('region:') and any(k in INSIDE.get(h['city'],()) or h['city']=='region:andalus' and at(k)[0]<4 and at(k)[1]>35.95 for k in cities))]   # "Yemen" adds nothing beside San'a'
        if co and any(h['city']=='madinah' for h in homes):   # what came before a Companion's emigration to Madinah is before the map begins
            homes=homes[next(k for k,h in enumerate(homes) if h['city']=='madinah'):]
        H_=[]
        for h in homes:
            if H_ and H_[-1]['city']==h['city'] and not (YOUNG.search(H_[-1].get('q') or '') and not YOUNG.search(h.get('q') or '')): H_[-1]['q']=H_[-1].get('q') or h.get('q'); continue
            H_.append(dict(h))
        homes=H_
        low=T0 if co or b is not None and b<T0 else b if b is not None else -99
        stays=[s for s in e.get('stays',[]) if s['from']<=d and (s.get('to') or s['from'])>=low]; onmap=[s for s in stays if not s['city'].startswith('region:') and place(s['city'])]
        if not homes and not onmap: left.append((i,n,'no place')); continue
        first=min([s['from'] for s in stays]+[d])
        on=T0 if co else b+20 if b is not None else d-40
        on=max(T0,min(on,max(first,b if b is not None else -99),d-1 if d>T0 else d))
        start=on if b is None or b<T0 else b
        Y0,Y1=start,d; yr={}
        if homes:
            N=len(homes); bd=[None]*(N+1); bd[0]=on; bd[N]=d+1; J=0
            if not co:
                while J<N-1 and YOUNG.search(homes[J].get('q') or '') and not homes[J+1].get('from'): J+=1
            if J:
                if start>=on: start=max(T0,on-20); Y0=start
                J=min(J,on-start) if on>start else 0
            for k in range(J+1): bd[k]=round(start+(on-start)*k/J) if J else on
            for k in range(J+1,N):
                x=homes[k].get('from')
                if x and on<x<=d and all(v is None or v<x for v in bd[:k]): bd[k]=x
            if N>1 and bd[N-1] is None and LATE.search(homes[-1].get('q') or ''): bd[N-1]=max(on+1,d-5)   # moved there "at the end of his life"
            k=J
            while k<N:
                j=k+1
                while bd[j] is None: j+=1
                for m in range(k+1,j): bd[m]=round(bd[k]+(bd[j]-bd[k])*(m-k)/(j-k))
                k=j
            for k in range(N):
                for y in range(start if k==0 else bd[k],bd[k+1]): yr[y]=('h',k)
        for k,s in enumerate(onmap):
            a=max(s['from'],start); z=max(a,min(s.get('to') or a,d))
            for y in range(a,z+1): yr[y]=('s',k)
        dc=e.get('diedCity'); dc=dc if dc and not dc.startswith('region:') and place(dc) else None
        cityof=lambda r:(homes if r[0]=='h' else onmap)[r[1]]['city'] if r[0]!='d' else dc
        if dc and (d not in yr or cityof(yr[d])!=dc): yr[d]=('d',0)
        if not homes:   # only dated stays: hold each until the next
            last=None
            for y in range(min(yr),d+1): last=yr.setdefault(y,last)
            start=min(yr); on=max(on,start)
        early=set()   # estimated years in a city that was not there yet: he stays where he was, or is not shown yet
        for y in range(start,d+1):
            c=cityof(yr[y])
            if y>=FOUNDED.get(c,-999): continue
            assert yr[y][0]=='h',(i,n,c,y); early.add(c)
            if y-1 in yr: yr[y]=yr[y-1]
            else: del yr[y]
        if early: start=min(yr); on=max(on,start)
        runs=[]
        for y in range(start,d+1):
            r=yr[y]
            if runs and cityof(runs[-1][0])==cityof(r): runs[-1][2]=y; r in runs[-1][3] or runs[-1][3].append(r)
            else: runs.append([r,y,y,[r]])
        S=[];L=[];D=[]; runs=share(runs,onmap,cityof,ORDER.get(i)); lands=set()
        for k,(r,a,z,ev,p0,p1) in enumerate(runs):
            c=cityof(r); src=(homes[r[1]] if r[0]=='h' else onmap[r[1]] if r[0]=='s' else {})
            sure=r[0]=='s' and bool(src.get('sure')) or r[0]=='d' and not e.get('diedAbout') or r[0]=='h' and bool(src.get('from')) and src.get('from')==a and not src.get('about')
            lab=(str(a) if a==z else f'{a} to {z}') if r[0]!='h' and all(x[0]!='h' for x in ev) else f'from {a}' if sure or r[0]=='h' and src.get('about') and src.get('from')==a else ''
            if lab and not sure: lab='about '+str(a)
            S.append([c,p0,p1,int(sure),lab]); items=[]
            for x in ev:
                if x[0]=='h':
                    h=homes[x[1]]; c_=cited(i,h['city'],a) if not h.get('q') else None
                    if c_: items+=c_
                    else: items.append(dict(q=Q(i,h.get('q')),**({} if h.get('q') else dict(note='The entry does not name this city. It is general knowledge.'))))
                elif x[0]=='s':
                    s=onmap[x[1]]; c_=cited(i,s['city'],s['from']) if not s.get('q') else None
                    if c_: items+=[dict(c_[0],say=s.get('say','')),*c_[1:]]; continue
                    items.append(dict(say=s.get('say',''),en=s.get('en',''),q=Q(i,s.get('q')),**({} if s.get('sure') else dict(note=s.get('note') or 'The year is worked out, the book does not state it with the place.'))))
            for j,s in enumerate(stays):
                if s not in onmap and a<=s['from']<=z and j not in lands: lands.add(j); items.append(dict(say=s.get('say',''),en=s.get('en',''),q=Q(i,s.get('q'))))
            if any(x[0]=='h' for x in ev) and not sure and not lab and (len(runs)>1): items.append(dict(note='The book gives no years here, so the map estimates them.'))
            en=(EXTRA.get(c) or CITY.get(c))[1]
            if c in early and a==FOUNDED[c]: items.append(dict(note=f'{en} was founded about {a} AH, so the map does not show anyone there earlier.'))
            D.append(items)
            say=next((onmap[x[1]].get('say') for x in ev if x[0]=='s' and x==r),'')
            L.append(say or (f'{n} passes away in {en}.' if r[0]=='d' else f'{n} in {en}.' if k==0 or r[0]!='h' else f'Then {en}, by estimate.' if not sure else f'{n} moves to {en}.'))
            if r[0]=='s' and sure and say: EV.append(dict(t=p0,c=c,i=i,say=say))
        end=dict(q=[dict(ar=Y['q'],at=f"{BOOK[Y['book']]}, vol. {Y['vol']}, p. {Y['page']}")],en=Y.get('en','')) if Y else dict(q=Q(i,e.get('diedQ')))
        if e.get('diedNote'): end['note']=e['diedNote'].replace('He was killed','He lost his life')
        lastc=cityof(runs[-1][0]); w=len(JUNK.sub('',TX[i]['text'])); w=BIG.get(i,0) or w
        p=dict(i=i,n=n,a=e['ar'],o=e.get('about','').rstrip('.')+'.',u=e.get('full',''),b=b,d=d,w=w,s=S,on=on,l=L)
        if e.get('bornNote') : p['ba']=1
        if e.get('diedAbout'): p['da']=1
        if co: p['co']=1
        if e.get('woman'): p['f']=1
        if dc: p['dc']=dc
        seen=[k for k in dict.fromkeys(e.get('seen',[])+[s['city'] for s in onmap]) if not k.startswith('region:') and k not in {s[0] for s in S} and place(k)]
        if seen: p['v']=seen
        if b is not None and e.get('bornQ'): D[0].insert(0,dict(say='Birth: '+('about ' if e.get('bornNote') else '')+(f'{b} AH' if b>0 else f'{-b} years before the Hijrah' if b<0 else 'the year before the Hijrah'),q=Q(i,e['bornQ']),note=e.get('bornNote') or e.get('bornAt','')))
        D=[x or [end] for x in D]; P.append(p); DET[i]={**{k:[{a:v for a,v in x.items() if v} for x in it] for k,it in enumerate(D)},'end':[{a:v for a,v in end.items() if v}]}
        EV.append(dict(t=d,c=lastc,i=i,w=w,say=f'{n} passes away'+(f' in {(EXTRA.get(dc) or CITY.get(dc))[1]}' if dc else '')+f". May Allah {'be pleased with' if co else 'have mercy on'} {'her' if e.get('woman') else 'him'}."))
W={p['i']:p['w'] for p in P}
for e in EV: e['w']=round(W[e['i']]*(1 if 'passes away' in e['say'] else 1.15))
# the five Imams, read by hand from five books
fq=lambda x:[dict(ar=q['ar'],at=q['book']+', '+q['at']) for q in x.get('q',[])]
it=lambda x:{k:v for k,v in dict(say=x.get('say'),en=x.get('en'),note=x.get('note'),q=fq(x)).items() if v}
back={v:k for k,v in FIVE.items()}
KEY={'qaysariyyah':'caesarea'}
for x in H['people']:
    i=back[x['id']]; S=[];L=[];D=[]; ST=x['stays']
    for k,s in enumerate(ST):
        c=KEY.get(s['c'],s['c']); assert place(c),c
        a,z=int(s['a']),int(s['b']); lab=(str(a) if a==z else f'{a} to {z}'); lab=lab if s['sure'] else 'about '+str(a)
        S.append([c,s['a'],s['b'],int(s['sure']),lab]); L.append(s['say'])
        D.append([it(s)]+[it(m) for m in x['moments'] if s['a']-1e-6<=m['t']<=s['b']+1e-6 and KEY.get(m['c'],m['c'])==c])
        if s['sure'] and k: EV.append(dict(t=a,c=c,i=i,w=60000,say=s['say']))
    for m in x['moments']: EV.append(dict(t=int(m['t']),c=KEY.get(m['c'],m['c']),i=i,w=90000,say=m['say']))
    dd=x['death']; dc=KEY.get(dd['c'],dd['c'])
    EV.append(dict(t=int(dd['t']),c=dc,i=i,w=95000,say=dd['say']))
    P.append(dict(i=i,n=x['name'],a=x['ar'],o=x['about'],u=x['full'],b=int(x['born']),d=int(x['died']),w=99999,s=S,on=max(int(x['born'])+20,0),l=L,dc=dc)); DET[i]={**dict(enumerate(D)),'end':[it(dd)]}
up=lambda s:('A'+s[1:] if s.startswith('al-') else s).replace(' Misr ',' Egypt ').replace(' Misr.',' Egypt.')   # a sentence starts with a capital
for e in EV: e['say']=up(e['say'])
for p in P: p['l']=[up(x) for x in p['l']]
for d_ in DET.values():
    for it_ in d_.values():
        for x in it_:
            for k in ('say','en'):
                if x.get(k): x[k]=up(x[k]) if k=='say' else x[k]
P.sort(key=lambda p:p['i']); EV.sort(key=lambda e:(e['t'],-e['w']))
for p in P:
    for s in p['s']: assert s[1]>=FOUNDED.get(s[0],-999),(p['n'],s)
PATHS=json.load(open('paths.json',encoding='utf8')); DET.update(PATHS['det'])   # the three paths, made by paths.py
used={s[0] for p in P for s in p['s']}|{v for p in P for v in p.get('v',[])}|{s[0] for w in PATHS['w'] for s in w['s']}
assert all(map(place,used))
C={}
for k in sorted(used):
    ar,en=(EXTRA.get(k) or CITY.get(k))[:2]; x=EXTRA[k][2] if k in EXTRA else XY[k]
    C[k]=dict(lon=round(x[0],3),lat=round(x[1],3),en=en,ar=ar)
idx=dict(p=P,w=PATHS['w'],c=C,ev=EV,open=240,star=6000,to=max(p['d'] for p in P),left=len(left)); idx['from']=T0
json.dump(idx,open('source/index.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
json.dump(DET,open('source/detail.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(P),'people',len(C),'places',len(EV),'events; dated stops',sum(s[3] for p in P for s in p['s']),'moves',sum(len(p['s'])>1 for p in P))
