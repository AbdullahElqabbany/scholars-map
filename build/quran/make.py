# quran/men.json (the men of the chains, read from Ghayat al-Nihayah) -> source/quran/index.json and detail.json, with a citation beside every fact; together.py puts it on the map.
# Stops on a quote that is not in the book. The same rules for estimates as merge.py and shafii/make.py
import json,re,sys,os,collections,runpy
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path[:0]=['shafii','.']; sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from cities import CITY
from extra import EXTRA,ALIAS as A0
from towns import TOWNS,ALIAS
from share import share
QT=runpy.run_path('quran/towns.py')['TOWNS']; load=lambda f:json.load(open(f,encoding='utf8')); XY=load('coords.json')
WHERE={**{k:(v[0],v[1],v[2]) for k,v in QT.items()},**{k:(v[0],v[1],XY[k]) for k,v in CITY.items() if k in XY},**{k:v[:3] for k,v in TOWNS.items()},**{k:v[:3] for k,v in EXTRA.items()}}
key=lambda k:A0.get(ALIAS.get(k,k),ALIAS.get(k,k)); en=lambda k:WHERE[k][1]; reg=lambda k:k.startswith('region:')
E={e['no']:e for e in load('source/quran/entries.json')}; TREE=load('source/quran/trees.json')   # page of al-Salasil al-Dhahabiyyah -> the dates printed on it
# men Ghayat al-Nihayah does not have: their quotes stand in the passages saved from other books, entry number 5000 + their number in the trees
SHORT={'سير أعلام النبلاء':'Siyar','تاريخ الإسلام':'Tarikh al-Islam','العبر في خبر من غبر':"al-Dhahabi, al-'Ibar",'معجم الشيوخ الكبير':"al-Dhahabi, Mu'jam al-Shuyukh",'الدرر الكامنة في أعيان المئة الثامنة':'Ibn Hajar, al-Durar al-Kaminah','التكملة لكتاب الصلة':'Ibn al-Abbar','الصلة':'Ibn Bashkuwal','التكملة لوفيات النقلة':'al-Mundhiri'}
OTHER=load('quran/others.json')
for x in load('source/quran/late.json'):
    A=[(f['quote'],f['source']) for f in (x.get('born'),x.get('died'),*x['places']) if f and f.get('source')]; at=lambda k:(lambda s:f"{SHORT.get(s['book'],s['book'])} {s['volume']}:{s['page']}")(x['sources'][k-1])
    if x['id']==462: x['sources'][1]['page']=171   # the page of his passing, corrected against the book
    E[5000+x['id']]=dict(text=' | '.join(q for q,_ in A),cites=[(q,at(k)) for q,k in A])
BOOK='Ibn al-Jazari'; CHAINS='al-Salasil al-Dhahabiyyah'; bad=[]
def cite(no,q):
    """the page a quote stands on: an entry that runs over pages keeps its page marks in 'marks', else its first page"""
    e=E[no]; p=e['text'].find(q)
    if p<0 and q in e.get('more',{}): return e['more'][q]
    if p<0: bad.append((no,q)); p=0
    if 'cites' in e: return next((c for t,c in e['cites'] if q in t),'')
    pg=e['page']
    for at,n in e.get('marks',[]):
        if at<=p: pg=n
    return f"{BOOK} {e['vol']}:{pg}"
# what other books, or other entries of this one, add to a man: quotes.json. The page is looked up in the texts of build/source
import lives
for x in load('quran/quotes.json'):
    if 'no' in x: c=cite(x['entry'],x['q']) if 'entry' in x else lives.quote(x['b'],x['q'])['at']; E[x['no']].setdefault('more',{})[x['q']]=re.sub(r"^(Siyar|Tarikh al-Islam|Tabaqat Ibn Sa'd|Tarikh Baghdad)[^,]*, vol\. (\d+), p\. (\d+)$",r'\1 \2:\3',c)
quote=lambda no,q:[dict(ar=q,at=cite(no,q))]
FOUNDED=dict(basrah=14,kufah=17,fustat=21,qayrawan=50,wasit=83,ramlah=96,baghdad=145,samarra=221,mahdiyyah=303,zahra=325,almeria=344,cairo=358,marrakesh=454,hillah=495,sijilmasa=140,fez=172,murcia=210)
young=lambda h:h.get('birth') or YOUNG.search(h['q']); YOUNG=re.compile('ولد|مولد|نشأ|منشأ|منشؤه|ولادت'); LATE=re.compile('[آا]خر عمره|أواخر عمره|بأخرة|بآخرة')
BIG=load('quran/known.json')   # the best known men lead the lists: the ten readers, their two transmitters each, and the authors of the books
T0=11; P=[];DET={};EV=[];ADD={};left=[]; cap=lambda s:'A'+s[1:] if s.startswith('al-') else s
def near(x): return ' '.join(k for k in('after','before') if x.get(k)) or ('about' if x.get('about') else '')
def ended(m):
    """-> year, is it approximate, the words for it, citation"""
    no=m['no']; x=m.get('died')
    if x:
        w=near(x); n=x.get('note') or (f"The book says {w} {x['y']}." if w in('after','before') else ''); return x['y'],bool(w),[{k:v for k,v in dict(q=quote(no,x['q']),en=x.get('en',''),note=n).items() if v}],cite(no,x['q'])
    x=m.get('tree')
    if not x: return None
    if x['text'] not in TREE[str(x['page'])]: bad.append((no,x))
    return x['y'],bool(x.get('about')),[dict(q=[dict(ar=x['text'],at=f"{CHAINS} {x['page']}")],note=f"Ghayat al-Nihayah gives no year. This is the one printed beside {'her' if m.get('woman') else 'his'} name in {CHAINS}."+(' '+x['note'] if x.get('note') else ''))],f"{CHAINS} {x['page']}"
for m in [*load('quran/men.json'),*OTHER]:
    no=m['no']; i=20000+no; n=m.get('name'); him='her' if m.get('woman') else 'him'; H=[dict(h,city=key(h['city'])) for h in m.get('homes',[])]; Sy=[dict(s,city=key(s['city'])) for s in m.get('stays',[])]; seen=[dict(s,city=key(s['city'])) for s in m.get('seen',[])]; dcx=m.get('diedCity') and dict(m['diedCity'],city=key(m['diedCity']['city']))
    for x in [*H,*Sy,*seen,*([dcx] if dcx else [])]: assert x['city'] in WHERE,(no,x['city'])
    fin=ended(m); born=m.get('born'); show=lambda x,**k:{a:v for a,v in dict(k,en=x.get('en',''),q=quote(no,x['q'])).items() if v}
    if m.get('map'):   # already on the map: he keeps his stops, and the towns this book adds go under "also travelled to"
        ADD[m['map']]=dict(o=m['about'],seen=[[x['city'],show(x,say=en(x['city']))] for x in [*Sy,*H,*seen,*([dcx] if dcx else [])] if not reg(x['city'])],end=[*fin,near(m['died'])] if m.get('died') else None,born=[born['y'],bool(near(born)),show(born),cite(no,born['q'])] if born else None); continue
    if not fin: left.append((no,m['ar'],'no year')); continue
    d,da,end,dq=fin; b=born['y'] if born else m.get('tree',{}).get('b') if not m.get('died') else None
    if b is not None and not 5<d-b<=130: bad.append((no,'born',b,'passed away',d))
    dc=dcx['city'] if dcx and not reg(dcx['city']) else None; co=bool(m.get('companion')); low=T0 if co or b is not None and b<T0 else b if b is not None else -99
    homes=[h for h in H if not(reg(h['city']) and any(not reg(o['city']) for o in H))] if len(H)>1 and not any('الأصل' in h['q'] for h in H if reg(h['city'])) else H
    onmap=sorted((s for s in Sy if low<=s['from']<=d and not reg(s['city'])),key=lambda s:s['from']); only_end=False
    if not homes and not onmap:
        if dcx: homes=[dict(dcx)]; only_end=True
        else: left.append((no,m['ar'],'only passed through' if seen else 'no city')); continue
    first=min([s['from'] for s in onmap]+[h['from'] for h in homes if h.get('from')]+[d]); on=T0 if co else b+20 if b is not None else d-40; on=max(T0,min(on,max(first,low),d-1 if d>T0 else d)); on-=int(bool(b is None and not co and homes and onmap and onmap[0]['from']==on>T0 and onmap[0]['city']!=homes[0]['city'] and len({s['city'] for s in onmap}|{h['city'] for h in homes})>1)); start=max(T0,b) if b is not None and b<T0 and not co and homes and young(homes[0]) else on if b is None or b<T0 or homes and not young(homes[0]) and not homes[0].get('nisba') else b; yr={}
    for k,h in enumerate(homes):
        t=[s['from'] for s in onmap if s['city']==h['city']]; h['j']=h.get('from') or (min(t) if t and k else None)
    if homes:
        N=len(homes); bd=[None]*(N+1); bd[0]=on; bd[N]=d+1; J=0
        while J<N-1 and young(homes[J]) and not homes[J+1].get('j'): J+=1
        if J:
            if start>=on: start=max(T0,on-20)
            J=min(J,on-start) if on>start else 0
        for k in range(J+1): bd[k]=round(start+(on-start)*k/J) if J else on
        for k in range(J+1,N):
            f=homes[k]['j']
            if f and start<f<=d and all(v is None or v<=f for v in bd[:k]): bd[k]=max(f,bd[0])
        if N>1 and bd[N-1] is None and LATE.search(homes[-1]['q']): bd[N-1]=max(on+1,d-5)
        k=J
        while k<N:
            j=k+1
            while bd[j] is None: j+=1
            for q in range(k+1,j): bd[q]=round(bd[k]+(bd[j]-bd[k])*(q-k)/(j-k))
            k=j
        for k in range(N):
            for y in range(start if k==0 else bd[k],bd[k+1]): yr[y]=('h',k)
    for k,s in enumerate(onmap):
        a=max(s['from'],start); z=max(a,min(s.get('to') or a,d))
        for y in range(a,z+1): yr[y]=('s',k)
    of=lambda r:(homes if r[0]=='h' else onmap)[r[1]]['city'] if r[0]!='d' else dc
    been=[];at=None;mine={h['city'] for h in homes}   # once the book dates him in one of his homes, an estimate does not send him back to a city he had left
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
    if early and yr: start=min(yr); on=max(on,start)
    runs=[]
    for y in range(start,d+1):
        r=yr[y]
        if runs and of(runs[-1][0])==of(r): runs[-1][2]=y; r in runs[-1][3] or runs[-1][3].append(r)
        else: runs.append([r,y,y,[r]])
    S=[];LN=[];DD={}; runs=share(runs,onmap,of)
    for k,(r,a,z,ev,p0,p1) in enumerate(runs):
        c=of(r); Hm=homes[r[1]] if r[0]=='h' else None; s0=onmap[r[1]] if r[0]=='s' else None
        sure=bool(s0 and s0.get('sure') and not s0.get('about')) or r[0]=='d' and not da or bool(Hm and Hm.get('from')==a and not Hm.get('about'))
        lab=(str(a) if a==z else f'{a} to {z}') if r[0]!='h' and all(v[0]!='h' for v in ev) else f'from {a}' if sure else ''
        if lab and not sure: lab='about '+str(a)
        items=[];src=None
        for v in ev:
            x=homes[v[1]] if v[0]=='h' else onmap[v[1]] if v[0]=='s' else dcx; src=src or x
            if v[0]=='h': items.append(show(x,note=f"The book names only the city where {'she' if m.get('woman') else 'he'} passed away." if only_end else x['note'] if x.get('note') else 'Only the nisbah points to this city.' if x.get('nisba') else ''))
            elif v[0]=='s': items.append(show(x,say=x['say'],note='' if x.get('sure') else x['note']))
        if any(v[0]=='h' for v in ev) and not sure and len(runs)>1: items.append(dict(note='The book gives no years here, so the map estimates them.'))
        if c in early and a==FOUNDED[c]: items.append(dict(note=f'{en(c)} was founded about {a} AH, so the map does not show anyone there earlier.'))
        S.append([c,p0,p1,int(sure),lab,cite(no,src['q'])]); DD[k]=items or end
        again=r[0]=='s' and any(r in q[3] for q in runs[:k]); say='' if again else next((onmap[v[1]]['say'] for v in ev if v[0]=='s' and v==r),'')
        LN.append(f'{n} is back in {en(c)}.' if again else say or (f'{n} passes away in {en(c)}.' if r[0]=='d' else f'{n} in {en(c)}.' if k==0 or r[0]!='h' else f'Then {en(c)}, by estimate.' if not sure else f'{n} moves to {en(c)}.'))
        for v in ev:
            o=onmap[v[1]] if v[0]=='s' else None
            if o and not again and o.get('sure') and not o.get('about') and (v==r or a<o['from']<=z): EV.append(dict(t=p0 if v==r else o['from'],c=c,i=i,say=o['say']))
    if dcx and not any(dcx['q'] in q['ar'] or q['ar'] in dcx['q'] for it in end for q in it.get('q',[])): end=end+[show(dcx)]
    elif dcx and m.get('died') and end[0]['q'][0]['ar'] in dcx['q']: end[0]=dict(end[0],**show(dcx))   # one line that has both the year and the city
    q=dict(i=i,n=n,a=m['ar'],o=m['about'].rstrip('.')+'.',u=m.get('full',''),b=b,d=d,w=len(E[no]['text']),s=S,on=on,l=LN,dq=dq,no=no)
    if born: q['bq']=cite(no,born['q']); DD['born']=[show(born,note=born.get('note') or (f"The book says {near(born)} {b}." if near(born) in('after','before') else ''))]
    elif b is not None: q['bq']=dq; DD['born']=[dict(q=end[0]['q'],note=f'Printed beside the name in {CHAINS}.')]
    if born and near(born): q['ba']=1
    if da: q['da']=1
    if co: q['co']=1
    if m.get('woman'): q['f']=1
    if dc: q['dc']=dc
    V={}
    for x in [*seen,*Sy]:
        if not reg(x['city']) and x['city'] not in {s[0] for s in S}: V.setdefault(x['city'],x)
    if V: q['v']=list(V); q['vq']=cite(no,next(iter(V.values()))['q']); DD['seen']=[show(x,say=en(k)) for k,x in V.items()]
    DD['end']=end; DET[i]={k:[{a:v for a,v in it.items() if v} for it in v] for k,v in DD.items()}; P.append(q)
    EV.append(dict(t=d,c=of(runs[-1][0]),i=i,say=f'{n} passes away'+(f' in {en(dc)}' if dc else '')+f". May Allah {'be pleased with' if co else 'have mercy on'} {him}."))
if bad: print('NOT IN THE BOOK, or a year that cannot be:',*bad,sep='\n  '); sys.exit(1)
star=sorted(p['w'] for p in P)[-max(1,len(P)//8)]; top={k:w for w,L in ((3.4,BIG['first']),(2,BIG['second'])) for k in L}
for p in P: p['w']=round(p['w']/star*6000); p['w']=max(p['w'],round(top.get(p.pop('no'),0)*6000)) if p['no'] in top else p['w']; p.pop('no',None)
W={p['i']:p['w'] for p in P}
for e in EV: e['say']=cap(e['say']); e['w']=round(W[e['i']]*(1 if 'passes away' in e['say'] else 1.15))
for p in P: p['l']=[cap(s) for s in p['l']]
used={s[0] for p in P for s in p['s']}|{v for p in P for v in p.get('v',[])}|{c for a in ADD.values() for c,_ in a['seen']}
C={k:dict(lon=round(WHERE[k][2][0],3),lat=round(WHERE[k][2][1],3),en=en(k),ar=WHERE[k][0]) for k in sorted(used)}
A=load('source/quran/left0.json')+[dict(no=5000+x['id'],ar=x['ar'],reason=x['reason']) for x in load('source/quran/left1.json')]+[dict(no=n,ar=a,reason=w) for n,a,w in left]; json.dump(sorted(A,key=lambda x:x['no']),open('quran/left.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
json.dump(dict(p=P,c=C,ev=EV,add=ADD,left=left),open('source/quran/index.json','w',encoding='utf8'),ensure_ascii=False); json.dump(DET,open('source/quran/detail.json','w',encoding='utf8'),ensure_ascii=False)
print(len(P),'men of the chains of the Quran, and',len(ADD),'who were on the map |',len(C),'places',len(EV),'events; dated stops',sum(s[3] for p in P for s in p['s']),'| left out',dict(collections.Counter(x['reason'] for x in A)))
