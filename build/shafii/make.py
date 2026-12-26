# the settled reading of the seven Shafi'i books -> source/shafii/index.json and detail.json, with a citation beside every fact; together.py puts it on the map.
#   make.py        from source/shafii/read/final.json      make.py sofar   from compare.py sofar, to look at the page before the reading is finished
import json,re,sys,os,glob,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path[:0]=['shafii','.']; sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from cities import CITY
from extra import EXTRA,ALIAS as A0
from towns import TOWNS,UNKNOWN,ALIAS
from settle import year,place,weave,NAMES,RANK,and_
from share import share
O='source/shafii/out/'; R='source/shafii/read/'
XY=json.load(open('coords.json',encoding='utf8')); E=json.load(open(O+'entries3.json',encoding='utf8')); GROUP=json.load(open(O+'people2.json'))['people']; SPAN={int(k):v for k,v in json.load(open(O+'classes.json')).items()}
WHERE={**{k:(v[0],v[1],XY[k]) for k,v in CITY.items() if k in XY},**{k:v[:3] for k,v in TOWNS.items()},**{k:v[:3] for k,v in EXTRA.items()}}
key=lambda k:A0.get(ALIAS.get(k,k),ALIAS.get(k,k)); en=lambda k:WHERE[k][1]

# ---------- citations ----------
MK=re.compile(r'PageV(\d+)P(\d+)'); JUNK=re.compile(r'PageV\d+P\d+|DIC_NIS\$|---|\s+'); MANY={'subki','isnawi','shuhba','dhahabi'}   # books of several volumes, each paged on its own
FLAT={}
def flat(e):
    """the entry without page markers and with single spaces, and where each of its letters stands in the original"""
    if e not in FLAT:
        t=E[e]['raw']; s=[];ix=[]; at=0
        def put(c,i):
            if c!=' ' or s and s[-1]!=' ': s.append(c); ix.append(i)
        for m in [*JUNK.finditer(t),None]:
            for i in range(at,m.start() if m else len(t)): put(t[i],i)
            if m: put(' ',m.start()); at=m.end()
        FLAT[e]=(''.join(s),ix)
    return FLAT[e]
def page(e,q):
    """volume and page of a quote: the marker stands at the end of its page, so it is the next one after the quote"""
    s,ix=flat(e); p=s.find(re.sub(r'\s+',' ',JUNK.sub(' ',q)).strip()); assert p>=0,(e,q); m=MK.search(E[e]['raw'],ix[p]); return (int(m[1]),int(m[2])) if m else tuple(E[e]['pl'])
def cite(e,q=None):
    v,p=page(e,q) if q else E[e]['p']; b=E[e]['b']; return f"{NAMES[b]} {v}:{p}" if b in MANY else f"{NAMES[b]} {p}"
quote=lambda c:[dict(ar=x,at=cite(c['e'],x)) for x in (c['q'],c.get('q2')) if x]
def cites(L):
    """all the pages, each book named once: Ibn Kathir 533, 534"""
    r={}
    for c in sorted(L,key=lambda c:RANK.index(E[c['e']]['b'])): n,_,at=cite(c['e'],c['q']).rpartition(' '); r.setdefault(n,{})[at]=1
    return ', '.join(n+' '+', '.join(v) for n,v in r.items())
book=lambda e:E[e]['b']

# ---------- people ----------
SOFAR=sys.argv[1:]==['sofar']; L={x['p']:x for x in json.load(open(R+('sofar' if SOFAR else 'final')+'.json',encoding='utf8'))}
JOURNEY=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'journeys.json'),encoding='utf8'))   # stays the books put in order without a year, placed by hand
HJ=json.load(open('journeys.json',encoding='utf8')) if os.path.exists('journeys.json') else {}   # the same for the hadith list, used where a man is on both and has none here
LISTS=('born','died','diedCity','homes','stays','seen','fiqh','knew')
for p,x in L.items():
    x['es']=[e for e in GROUP[p] if e not in x.get('not',[])]
    for k in LISTS: x.setdefault(k,[])
    x['stays']+=JOURNEY.get(str(p),[])
    for k in('diedCity','homes','stays','seen'):
        for c in x[k]: c['city']=key(c['city'])
J=json.load(open(R+'doubles.json')) if os.path.exists(R+'doubles.json') else {}
if SOFAR:   # pairs a reader named, where the years do not speak against it; the rest wait for someone to look
    from doubles import pairs
    y=lambda p:{c['y'] for c in L[p]['died']}
    for (a,b),w in pairs.items():
        if w=='reader' and a in L and b in L and (not y(a) or not y(b) or y(a)&y(b)): J.setdefault(f'{a}-{b}','same')
if J:   # one man the program had split in two
    up={}
    def top(p):
        while p in up: p=up[p]
        return p
    for k,v in J.items():
        a,b=(top(int(i)) for i in k.split('-'))
        if v=='same' and a!=b and a in L and b in L:
            if len(L[a]['es'])<len(L[b]['es']): a,b=b,a
            x,y=L[a],L.pop(b); up[b]=a; x['es']+=y['es']
            if len(y['homes'])>len(x['homes']): x['homes'],y['homes']=y['homes'],x['homes']
            for k in LISTS: x[k]+=y[k]
            for k in('about','full','woman'):
                if y.get(k) and not x.get(k): x[k]=y[k]
SETTLED=re.compile('نزيل|نزل|سكن|استوطن|قطن|أقام')
# scholars who are also on the hadith list: Tadhkirat al-Huffaz joins the seven books as one more
BOTH={}; HL={x['i']:x for x in json.load(open('scholars.json',encoding='utf8'))}; HE=json.load(open('source/entries.json',encoding='utf8')); HX={x['i']:k for k,x in enumerate(HE)}; OTHER={x['i'] for x in json.load(open('years.json',encoding='utf8'))}
for h,(p,_,_) in json.load(open('overlap.json',encoding='utf8')).items():
    h=int(h); p=next((q for q in [p,globals().get('up',{}).get(p)] if q in L),None); y=HL.get(h)
    if p is None or not y: continue
    BOTH[p]=h; e=len(E); k=HX[h]; m=[(int(a),int(b)) for x in HE[k:k+12] for a,b in MK.findall(x['text'])]; own=[(int(a),int(b)) for a,b in MK.findall(HE[k]['text'])]
    after=m[len(own)] if len(m)>len(own) else m[-1]; E.append(dict(b='dhahabi',raw=re.sub(r'~:\w+:|[\[\]]',' ',HE[k]['text']),p=m[0],pl=after,sec='',sub='')); x=L[p]; x['es'].append(e)
    if y.get('died') and y.get('diedQ') and h not in OTHER: x['died'].append(dict(y=y['died'],e=e,q=y['diedQ'],**({'about':True} if y.get('diedAbout') else {})))
    if y.get('born') and y.get('bornQ'): x['born'].append(dict(y=y['born'],e=e,q=y['bornQ'],**({'worked':True} if y.get('bornNote') else {})))
    if y.get('diedCity') and y.get('diedQ'): x['diedCity'].append(dict(city=key(y['diedCity']),e=e,q=y['diedQ']))
    # his cities in one order. Where the two share none, al-Dhahabi's come first, since he opens with where a man is from, unless they are where he settled
    mine=[dict(c,city=key(c['city']),e=e) for c in y.get('homes',[]) if c.get('q')]; a,b=([h['city'] for h in l] for l in(x['homes'],mine)); x['homes']+=mine
    way=weave(a,b) if set(a)&set(b) or any(SETTLED.search(h['q']) for h in mine) and not any(SETTLED.search(h['q']) for h in x['homes'][:len(a)]) else b+a; x['homes'].sort(key=lambda h:way.index(h['city']))
    own=[s for q in [p,*(a for a,b in globals().get('up',{}).items() if b==p)] for s in JOURNEY.get(str(q),[])]; end=lambda s:s.get('to') or s['from']
    firm=[s for s in x['stays'] if s.get('sure') and not s.get('about')]
    for s in HJ.get(str(h),[]):
        if any(s['from']<=end(o) and o['from']<=end(s) for o in own) or any(s['from']==o['from'] and not o['city'].startswith('region:') for o in firm): continue
        s=dict(s,city=key(s['city']),e=e); cut=min((o['from'] for o in firm if s['from']<o['from']<=end(s)),default=None); x['stays'].append(dict(s,to=cut-1) if cut else s)   # where both lists placed a journey, the second fills the years the first leaves open
    had={(s['city'],s['from']) for s in x['stays']}; x['stays']+=[dict(s,city=key(s['city']),e=e) for s in y.get('stays',[]) if s.get('q') and (key(s['city']),s['from']) not in had]
HAND=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hand.json'),encoding='utf8'))   # a few men read by eye: what to leave out, what to add, and why
for p,h in HAND.items():
    x=L[int(p)]
    for k,c,*y in h.get('drop',[]): n=len(x[k]); x[k]=[s for s in x[k] if not(s['city']==c and (not y or s['from']==y[0]))]; assert len(x[k])<n,(p,k,c)
    x['stays']+=h.get('add',[]); x['seen']+=h.get('seen',[]); x.update({k:h[k] for k in('name','ar','full','about') if k in h})
    for c,y,t in h.get('say',[]):
        m=[s for s in x['stays'] if s['city']==c and s['from']==y]; assert m,(p,c,y)
        for s in m: s['say']=t
DROP=set(json.load(open(R+'drop.json'))) if os.path.exists(R+'drop.json') else {988,1571,2034,2057,2108,2120,2255,2261,2411}   # headings and passing mentions, not entries on a person

# cities founded after the map begins; an estimate never puts anyone there before that year
FOUNDED=dict(samarra=221,mahdiyyah=303,zahra=325,almeria=344,cairo=358,marrakesh=454,hillah=495,sijilmasa=140,fez=172,murcia=210)|{'dhu-jiblah':458,'mansurah':616,'sultaniyyah':704,'siryaqus':725,'taizz':550,'hisn-kayfa':17,'karak':536,'salihiyyah-damascus':555,'qalat-bani-hammad':398}
CAME0={1681,783,2392,1007,1916,1938,1961,1987,2405,1843}   # the same for the first town the books name: nothing is known of him before that year
MEANT={109:(350,"The printed copy has 305, which cannot be the year: al-Hakim, born in 321, narrates from him. In Arabic 305 and 350 are written almost alike, so the map takes 350."),
    790:(555,"The printed copy has 505, which cannot be the year: Ibn al-Sam'ani, born in 506, narrates from him. The word for fifty seems to have dropped out, so the map takes 555.")}   # one printed year, no chapter to go by
FIRST={656:'bayhaq'}   # read by eye: his father's land, which the books name last
CAME={221,1627,710,788,1128,1145,1358,1540,1566,1584,1793,1875,1917,2032}   # read by eye: the first dated line in his undated home says he came to it that year. For others it only finds him there
YOUNG=re.compile('ولد|مولد|نشأ|منشأ|منشؤه|ولادت'); LATE=re.compile('[آا]خر عمره|أواخر عمره|بأخرة|بآخرة')
def arrived(h):
    """the words say he came to this town, so it is not where he grew up"""
    a=WHERE[h['city']][0].replace('ال','',1).split()[0]; return any(re.search(r'(نزيل|نزل|سكن|استوطن|استقر|قدم|ورد|دخل)\S*\s+(إلى\s+|بمدينة\s+|مدينة\s+)?\S*('+re.escape(a)+('|مصر|القاهرة' if h['city'] in('cairo','fustat') else '')+')',c['q']) for c in h['c'])
box=lambda k:WHERE[k][2]
INSIDE={'region:sham':lambda x,y:34<x<39 and 30<y<37.3,'region:yemen':lambda x,y:42.3<x<49.5 and 12.5<y<17.6,'region:iraq':lambda x,y:42.5<x<48.3 and 30<y<35.3,'region:hijaz':lambda x,y:35<x<41 and 20<y<29,'region:khurasan':lambda x,y:56<x<69 and 33<y<39,'region:andalus':lambda x,y:x<4 and y>35.95,
 'region:maghrib':lambda x,y:x<11.5 and 29<y<37.3,'region:jazirah':lambda x,y:37.5<x<43.6 and 35.5<y<38.5,'region:egypt':lambda x,y:29<x<34 and 24<y<31.7,'region:faris':lambda x,y:50<x<55 and 27.5<y<31,'region:tabaristan':lambda x,y:50.5<x<54.5 and 35.8<y<37.2,'region:azerbaijan':lambda x,y:44<x<49 and 36.5<y<40,
 'region:india':lambda x,y:x>68 and y<33,'region:sind':lambda x,y:65<x<71 and 23<y<29,'region:rum':lambda x,y:27<x<41 and 36.5<y<41.5,'region:khuzistan':lambda x,y:47.5<x<50.5 and 30<y<32.8,'region:sughd':lambda x,y:64<x<69 and 38.5<y<40.6}
# how often each printed book gives a year of passing away that stands alone against two or more others that agree with each other: the count behind RANK
def count():
    n=collections.Counter(); one=collections.Counter()
    for x in L.values():
        Y=collections.defaultdict(set)
        for c in x['died']:
            if not c.get('about') and c.get('how') not in('other','rejects'): Y[book(c['e'])].add(c['y'])
        Y={b:y.pop() for b,y in Y.items() if len(y)==1}
        for b,y in Y.items():
            o={v for k,v in Y.items() if k!=b}
            if len(Y)>2 and len(o)==1: n[b]+=1; one[b]+=y not in o
    return {b:(n[b],one[b]) for b in RANK}
WROTE=dict(dhahabi=748,salah=643,subki=771,isnawi=772,shuhba=851,kathir=774,mulaqqin=804,shirazi=476)
COUNT=count(); assert sorted(RANK,key=lambda b:(round(100*COUNT[b][1]/COUNT[b][0]),WROTE[b]))==RANK,COUNT   # level to the nearest 1 in 100: the earlier author goes first
T0=11; PEOPLE=[];DET={};EV=[]; left=collections.Counter(); miss=collections.Counter(); RULE=collections.Counter(); odd=[]
def ok(k):
    if k in WHERE: return True
    if k not in UNKNOWN: miss[k]+=1
    return False
SAME={'al-Taflisi':'al-Tiflisi','Abu Ishaq al-Shirazi':'al-Shirazi',"'Abd al-Ghafir al-Farisi":"'Abd al-Ghafir",'al-Silafi himself':'al-Silafi','Hamzah al-Sahmi':'al-Sahmi',"'Abd al-Rahim ibn al-Sam'ani":"'Abd al-Rahim Ibn al-Sam'ani"}   # one name for one source
def words(c):
    """a quote with its page, and whose word it is when the author passes it on from someone else"""
    q=quote(c); by=c.get('by'); by=SAME.get(by,by)
    if by and by!='another writer' and by!=NAMES[book(c['e'])]: q[-1]['at']+=', from '+by
    return q
def others(s):
    """the other years, highest book first, each book in its own words, then why the map has the year it has"""
    r=[];Y=collections.OrderedDict()
    for c in s['others']:
        if not any(book(o['e'])==book(c['e']) for o in Y.get(c['y'],[])): Y.setdefault(c['y'],[]).append(c)
    for y,C in Y.items():
        for k,c in enumerate(C): r.append(dict(q=words(c),**({} if k else dict(say=f"Another date: {'about ' if all(c.get('about') for c in C) else ''}{y} AH"))))
    if s['why']: r.append(dict(note=s['why'],how=1))
    return r
def told(s):
    """the words the year is taken from, and where the other books that agree have it"""
    same=[c for c in s['all'] if c['y']==s['y'] and c['e']!=s['use']['e']]; return dict(q=words(s['use']),**({'note':'Also '+cites(same)} if same else {}))
for p,x in sorted(L.items()):
    if p in DROP or not x['es']: left['not a person']+=1; continue
    n=x['name']; him='her' if x.get('woman') else 'him'
    for c in x['born']:
        if c.get('worked'): c['about']=True
    D=year(x['died'],book,SPAN) if not x['died'] or not all(c.get('slip') and c['e'] in SPAN for c in x['died']) else None   # one printed year, and it cannot be right: his chapter says more
    if D and p in MEANT: D['y']=MEANT[p][0]; D['use']=dict(D['use'],y=D['y'],about=True)
    if D:
        for c in x['born']:
            if not 5<D['y']-c['y']<=130: c['slip']='before or after his lifetime'   # al-Warki is said to have reached 130
    B=year(x['born'],book); RULE.update([f"died {D['rule']}"] if D else []); RULE.update([f"born {B['rule']}"] if B else [])
    for s,k in((D,'died'),(B,'born')):
        if s: s['all']=x[k]
    if D: d=D['y']; da=bool(D['use'].get('about')); dq=cite(D['use']['e'],D['use']['q'])+(', other dates' if D['others'] else ''); end=[dict(told(D),note=MEANT[p][1])] if p in MEANT else [told(D),*others(D)]
    else:   # no book gives the year: the middle of the years its chapter covers, when that is no more than thirty
        S=sorted((SPAN[e][1]-SPAN[e][0],e) for e in x['es'] if e in SPAN)
        if not S or S[0][0]>30: left['no year']+=1; continue
        e=S[0][1]; a,z=SPAN[e]; d=(a+z)//2; da=True; dq=cite(e)+', by its chapter'; head=(E[e]['sub'] if E[e]['b']=='kathir' and E[e]['sub'] else E[e]['sec']).strip()
        end=[dict(q=[dict(ar=head,at=cite(e))],note=(f"The printed copy has {x['died'][0]['y']}, which cannot be the year." if x['died'] else 'No book gives the year.')+f' {NAMES[E[e]["b"]]} has {him} in the chapter of those who passed away from {a} to {z}, so the map takes the middle.')]
    b=B['y'] if B else None; ba=bool(B and B['use'].get('about'))
    if b is not None and not 5<d-b<=130: odd.append((p,n,'born',b,'passed away',d)); b=B=None
    C=place(x['diedCity'],book); dc=C['city'] if C and ok(C['city']) and not C['city'].startswith('region:') else None
    # homes: one stop for each city, with every book that names it
    homes=[]
    if p in FIRST: x['homes'].sort(key=lambda h:h['city']!=FIRST[p])
    for h in x['homes']:
        if not ok(h['city']): continue
        o=next((o for o in homes if o['city']==h['city']),None)
        if o: o['c'].append(h)
        else: homes.append(dict(city=h['city'],c=[h]))
    towns={h['city'] for h in homes if not h['city'].startswith('region:')}
    homes=[h for h in homes if not(h['city'].startswith('region:') and any(INSIDE.get(h['city'],lambda *a:False)(*box(k)) for k in towns))]   # "Yemen" adds nothing beside Zabid
    for h in homes: h['from']=next((c['from'] for c in h['c'] if c.get('from')),None); h['q']=' '.join(c['q'] for c in h['c'])
    grew=lambda h:bool(YOUNG.search(h['q'])) or not arrived(h)
    low=b if b is not None else -99
    stays=[s for s in x['stays'] if low<=s['from']<=d]; onmap=[s for s in stays if ok(s['city']) and (not s['city'].startswith('region:') or (s.get('note') or s.get('sure') and not s.get('about') and (s.get('to') or 0)>s['from']) and s['city'] in WHERE and not any(t is not s and t['from']==s['from'] and not t['city'].startswith('region:') for t in stays))]   # a journey may name only the land
    onmap.sort(key=lambda s:s['from'])
    only_end=False
    if not homes and not onmap:
        if dc: homes=[dict(city=dc,c=x['diedCity'] and [c for c in x['diedCity'] if c['city']==dc],q='',**{'from':None})]; only_end=True
        else: left['no place']+=1; continue
    first=min([s['from'] for s in stays]+[d]); on=b+20 if b is not None else d-40; on=max(T0,min(on,max(first,low),d-1)); start=on if b is None or b<T0 or homes and not grew(homes[0]) else b; yr={}
    for k,h in enumerate(homes):
        t=[s for s in onmap if s['city']==h['city']]; h['j']=h['from'] or (min(s['from'] for s in t) if any(s.get('note') for s in t) and (k or not grew(h)) or not k and p in CAME0 and t else None)   # where a journey was placed, it says when he came there
    came=homes[0]['j'] if homes else None
    if p in CAME0 and came: start=min(first,came); on=max(on,start)
    elif came and first>=came and on<came<d: on=start=came   # the first thing known of him is the year he came, so the map does not show him before it
    if homes:
        N=len(homes); bd=[None]*(N+1); bd[0]=on; bd[N]=d+1; J=0
        while J<N-1 and YOUNG.search(homes[J]['q']) and not homes[J+1]['from'] and not(b is not None and (homes[J+1]['j'] or 0)>on and not YOUNG.search(homes[J+1]['q'])): J+=1
        if J:
            if start>=on: start=max(T0,on-20)
            J=min(J,on-start) if on>start else 0
        for k in range(J+1): bd[k]=round(start+(on-start)*k/J) if J else on
        for k in range(J+1,N):
            f=homes[k]['j']
            if f and on<f<=d and all(v is None or v<f for v in bd[:k]): bd[k]=f
        if N>1 and bd[N-1] is None and LATE.search(homes[-1]['q']): bd[N-1]=max(on+1,d-5)
        k=J
        while k<N:
            j=k+1
            while bd[j] is None: j+=1
            for m in range(k+1,j): bd[m]=round(bd[k]+(bd[j]-bd[k])*(m-k)/(j-k))
            k=j
        for k in range(1,N) if p in CAME else ():   # his own books date his coming, so an estimate does not put him there before it
            f=min((s['from'] for s in onmap if s['city']==homes[k]['city']),default=0)
            if not homes[k]['from'] and bd[k]<f<bd[k+1]: bd[k]=f
        for k in range(N):
            for y in range(start if k==0 else bd[k],bd[k+1]): yr[y]=('h',k)
    for k,s in enumerate(onmap):
        a=max(s['from'],start); z=max(a,min(s.get('to') or a,d))
        for y in range(a,z+1): yr[y]=('s',k)
    of=lambda r:(homes if r[0]=='h' else onmap)[r[1]]['city'] if r[0]!='d' else dc
    # once the books date him in one of his homes, an estimate does not send him back to a city he had already left
    been=[]; at=None; mine={h['city'] for h in homes}
    for y in range(start,d+1):
        if y not in yr: continue
        c=of(yr[y])
        if yr[y][0]=='h' and at and c!=at[0]:
            if c in at[2] and homes[yr[y][1]]['j'] not in range(at[1]+1,y+1): yr[y]=at[3]; c=at[0]
            else: at=None
        elif yr[y][0]=='s' and c in mine and (at is None or c!=at[0]) and onmap[yr[y][1]].get('sure'): at=(c,y,set(been)-{c},yr[y])
        elif yr[y][0]=='s' and c in mine and at and c!=at[0]: at=None
        if c not in been: been.append(c)
    if dc and (d not in yr or of(yr[d])!=dc): yr[d]=('d',0)
    if not homes:
        last=None
        for y in range(min(yr),d+1): last=yr.setdefault(y,last)
        start=min(yr); on=max(on,start)
    early=set()
    for y in range(start,d+1):
        c=of(yr[y])
        if y>=FOUNDED.get(c,-999) or yr[y][0]!='h': continue
        early.add(c)
        if y-1 in yr: yr[y]=yr[y-1]
        else: del yr[y]
    if early: start=min(yr); on=max(on,start)
    runs=[]
    for y in range(start,d+1):
        r=yr[y]
        if runs and of(runs[-1][0])==of(r): runs[-1][2]=y; r in runs[-1][3] or runs[-1][3].append(r)
        else: runs.append([r,y,y,[r]])
    S=[];LN=[];DD={}; runs=share(runs,onmap,of,HAND.get(str(p),{}).get('order')); lands=set()
    for k,(r,a,z,ev,p0,p1) in enumerate(runs):
        c=of(r); H=homes[r[1]] if r[0]=='h' else None; s0=onmap[r[1]] if r[0]=='s' else None
        sure=bool(s0 and s0.get('sure') and not s0.get('about')) or r[0]=='d' and not da or bool(H and H['from'] and H['from']==a)
        lab=(str(a) if a==z else f'{a} to {z}') if r[0]!='h' and all(v[0]!='h' for v in ev) else f'from {a}' if sure else ''
        if lab and not sure: lab='about '+str(a)
        items=[]; src=[]
        for v in ev:
            if v[0]=='h':
                if only_end: items.append(dict(note='The books name only the city where '+('she' if x.get('woman') else 'he')+' passed away.')); src+=homes[v[1]]['c']; continue
                C_=homes[v[1]]['c']; items+=[dict(q=quote(c)) for c in C_[:3]]; src+=C_
                if len(C_)>3: items.append(dict(note='Also '+cites(C_[3:])))
            elif v[0]=='s':
                s=onmap[v[1]]; items.append(dict(say=s['say'],en=s['en'],q=quote(s),**({} if s.get('sure') else dict(note=s.get('note') or 'The year is worked out, the book does not state it with the place.')))); src.append(s)
        for j,s in enumerate(stays):
            if s not in onmap and a<=s['from']<=z and j not in lands: lands.add(j); items.append(dict(say=s['say'],en=s['en'],q=quote(s)))
        if any(v[0]=='h' for v in ev) and not sure and len(runs)>1: items.append(dict(note='The books give no years here, so the map estimates them.'))
        if c in early and a==FOUNDED[c]: items.append(dict(note=f'{en(c)} was founded about {a} AH, so the map does not show anyone there earlier.'))
        if not src and C: src=[C['use']]   # a stop that is only the place of passing away
        at=cite(src[0]['e'],src[0]['q']) if src else ''
        S.append([c,p0,p1,int(sure),lab,at]); DD[k]=items
        say=next((onmap[v[1]]['say'] for v in ev if v[0]=='s' and v==r),''); again=r[0]=='s' and any(r in q[3] for q in runs[:k])
        if again: say=f'{n} is back in {en(c)}.'
        LN.append(say or (f'{n} passes away in {en(c)}.' if r[0]=='d' else f'{n} in {en(c)}.' if k==0 or r[0]!='h' else f'Then {en(c)}, by estimate.' if not sure else f'{n} moves to {en(c)}.'))
        if r[0]=='s' and sure and say and not again: EV.append(dict(t=p0,c=c,i=p,say=say))
        if r[0]=='s':   # something the books date while he was already in the city
            for v in ev:
                o=onmap[v[1]] if v[0]=='s' and v!=r else None
                if o and o.get('sure') and not o.get('about') and o.get('say') and a<o['from']<=z: EV.append(dict(t=o['from'],c=c,i=p,say=o['say']))
    if C and ok(C['city']):
        # the words for the place, unless a quote already shown has them
        shown=[q['ar'] for it in end for q in it.get('q',[])]; mine=[c for c in C['all'] if c['city']==C['city']]
        if not any(c['q'] in q for c in mine for q in shown):
            own=next((c for c in mine if D and c['e']==D['use']['e']),None)
            if own and D['use']['q'] in own['q']: end[0]['q']=quote(own)
            else: end.insert(1,dict(q=quote(own or C['use'])))
        for c in C['others']:
            if ok(c['city']): end.append(dict(say=f"Another place: {en(c['city'])}",q=quote(c)))
        if C['others'] and C['why']: end.append(dict(note=C['why'],how=1))
    w=len({book(e) for e in x['es']})*2500+min(20000,sum(len(E[e]['raw']) for e in x['es']))
    q=dict(i=p,n=n,a=x['ar'],o=(x.get('about','').rstrip('.')+'.') if x.get('about') else '',u=x.get('full',''),b=b,d=d,w=w,s=S,on=on,l=LN,dq=dq)
    if B: q['bq']=cite(B['use']['e'],B['use']['q'])+(', other dates' if B['others'] else ''); DD['born']=[told(B),*others(B)]
    if ba and B: q['ba']=1
    if da: q['da']=1
    if x.get('woman'): q['f']=1
    if dc: q['dc']=dc
    seen={}
    for c in x['seen']+stays:   # and a town the map had no year for
        if ok(c['city']) and not c['city'].startswith('region:') and c['city'] not in {s[0] for s in S}: seen.setdefault(c['city'],c)
    if seen: q['v']=list(seen); q['vq']=cites(seen.values()); DD['seen']=[dict(say=en(k),q=quote(c)) for k,c in seen.items()]
    DD['end']=end; DET[p]={k:[{a:v for a,v in it.items() if v} for it in v] for k,v in DD.items()}; PEOPLE.append(q)
    EV.append(dict(t=d,c=of(runs[-1][0]),i=p,say=f'{n} passes away'+(f' in {en(dc)}' if dc else '')+f'. May Allah have mercy on {him}.'))
cap=lambda s:'A'+s[1:] if s.startswith('al-') else s
W={p['i']:p['w'] for p in PEOPLE}
for e in EV: e['say']=cap(e['say']); e['w']=round(W[e['i']]*(1 if 'passes away' in e['say'] else 1.15))
for p in PEOPLE: p['l']=[cap(s) for s in p['l']]
EV.sort(key=lambda e:(e['t'],-e['w'])); used={s[0] for p in PEOPLE for s in p['s']}|{v for p in PEOPLE for v in p.get('v',[])}
C={k:dict(lon=round(box(k)[0],3),lat=round(box(k)[1],3),en=en(k),ar=WHERE[k][0]) for k in sorted(used)}
end=max(p['d'] for p in PEOPLE); star=sorted(W.values())[-len(W)//8]
idx={'p':PEOPLE,'w':[],'c':C,'ev':EV,'open':450,'star':star,'to':end,'left':left['no year']+left['no place'],'from':T0}
idx['both']=BOTH; idx['count']=COUNT; json.dump(idx,open('source/shafii/index.json','w',encoding='utf8'),ensure_ascii=False); json.dump(DET,open('source/shafii/detail.json','w',encoding='utf8'),ensure_ascii=False)   # for together.py
print(len(PEOPLE),'people',len(C),'places',len(EV),'events; dated stops',sum(s[3] for p in PEOPLE for s in p['s']),'moves',sum(len(p['s'])>1 for p in PEOPLE),'| left out',dict(left),'| to',end)
print('rules',dict(sorted(RULE.items()))); print('towns without a place',dict(miss)); print('odd ages',odd)
