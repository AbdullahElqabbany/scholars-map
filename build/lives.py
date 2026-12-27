# lives settled by hand from the books, after a comparison with outside biographies -> lives.json, which together.py puts over the estimates
#   lives.py check FILE   says what is wrong in a file of proposed lives      lives.py add FILE   takes them into lives.json, each quote cut out of its book with its page
# {"615":{"born":{"y":202},"stops":[{"city":"sijistan","from":202,"when":"estimate","say":"","items":[{"b":"siyar","q":"exact words","en":"","note":""}],"keep":["sijistan",202]}],"seen":["ruha"],"why":""}}
# when: dated (the book gives the year), about (worked out, the note says from what), estimate (the book gives only the order or the place). A stop ends where the next begins; stops of one year share it in their order.
# keep: carry over what the card already shows for this city and year. b: siyar, tb, ti, sad, shirazi, T + number (Tadhkirat al-Huffaz), S + number (entries3.json)
import json,os,re,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=['.','shafii']; sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
load=lambda f:json.load(open(f,encoding='utf8'))
MANY={'subki','isnawi','shuhba','dhahabi'}; MARK=re.compile(r'PageV(\d+)P(\d+)'); CUT=re.compile(r'PageV\d+P\d+|DIC_NIS\$|---|\s+')

def quote(b,q):
    """the words as they stand in the book, and their page"""
    if b[0]!='S' or not b[1:].isdigit():
        global find
        if 'find' not in globals():
            src=open('cites.py',encoding='utf8').read(); ns={'__file__':os.path.abspath('cites.py')}; exec(compile(src[:src.index('out={}')],'cites.py','exec'),ns); find=ns['find']
        return find(b,q)
    global E3,NAMES
    if 'E3' not in globals():
        from settle import NAMES as N
        E3=load('source/shafii/out/entries3.json'); NAMES=N
    e=E3[int(b[1:])]; raw=e['raw']; s=[];ix=[]; at=0
    for m in [*CUT.finditer(raw),None]:
        for i in range(at,m.start() if m else len(raw)): s.append(raw[i]); ix.append(i)
        if m and s and s[-1]!=' ': s.append(' '); ix.append(m.start())
        if m: at=m.end()
    s=''.join(s); assert q in s,(b,q,'not found'); m=MARK.search(raw,ix[s.index(q)]); v,p=(int(m[1]),int(m[2])) if m else e['pl']
    return dict(ar=q,at=f"{NAMES[e['b']]} {v}:{p}" if e['b'] in MANY else f"{NAMES[e['b']]} {p}")

def frozen(i,L,P,D,C):
    """one life checked, with everything it needs inside it"""
    bad=[]; p=P[i]; d=D[str(i)]; out=dict(stops=[]); last=None
    if not L.get('stops'): return None,['no stops']
    def items(xs,where):
        r=[]
        for x in xs or []:
            y={}
            try: y['q']=[quote(x['b'],q) for q in ([x['q']] if isinstance(x['q'],str) else x['q'])] if x.get('q') else []
            except AssertionError as err: bad.append(f'{where}: {err}')
            if y.get('q') and not x.get('en'): bad.append(f'{where}: no English')
            if '\u2014' in json.dumps(x,ensure_ascii=False) or '\u2013' in json.dumps(x,ensure_ascii=False): bad.append(f'{where}: a dash')
            r.append({k:v for k,v in dict(say=x.get('say',''),en=x.get('en',''),**y,note=x.get('note','')).items() if v})
        return r
    if L.get('born'): out['born']=dict(y=L['born']['y'],about=bool(L['born'].get('about')),items=items(L['born'].get('items'),'born'))
    b=(L.get('born') or {}).get('y',p.get('b'))
    for k,s in enumerate(L['stops']):
        w=f"{s.get('city')} {s.get('from')}"
        if s['city'] not in C: bad.append(f'{w}: no such town on the map')
        if s.get('when') not in ('dated','about','estimate'): bad.append(f'{w}: when is dated, about or estimate')
        if last and (s['from']<last['from'] or s['city']==last['city'] and s.get('when')!='dated'): bad.append(f"{w}: follows {last['city']} {last['from']}")
        if b and s['from']<max(b,11) or s['from']>p['d']: bad.append(f'{w}: outside the life {b} to {p["d"]}')
        its=[]
        if s.get('keep'):
            c,y=s['keep']; hit=[n for n,x in enumerate(p['s']) if x[0]==c and int(x[1])<=y<max(x[2],x[1]+1)]
            if hit: its=[x for x in d[str(hit[0])] if x.get('q') or x.get('say') or 'estimates them' not in x.get('note','')]
            else: bad.append(f"{w}: keep {s['keep']} is not on the card: {[x[:3] for x in p['s']]}")
        its=[*items(s.get('items'),w),*its]
        if not any(x.get('q') for x in its): bad.append(f'{w}: no quote')
        if s.get('when')=='about' and not any(x.get('note') for x in its): bad.append(f'{w}: about needs a note that says what the year is worked out from')
        if s.get('say') and not s['say'].endswith('.'): bad.append(f'{w}: say ends with a full stop')
        out['stops'].append(dict(city=s['city'],**{'from':s['from']},when=s['when'],say=s.get('say',''),items=its)); last=s
    known={x[0] for x in p['s']}|set(p.get('v',[])); now={s['city'] for s in L['stops']}|set(L.get('seen',[]))|set(L.get('left',{}))
    if known-now: bad.append(f'towns of the card that are gone: {sorted(known-now)}. Keep them in stops or seen, or give the reason in "left":{{"town":"why"}}')
    out['seen']=[c for c in L.get('seen',[]) if c not in {s['city'] for s in L['stops']}]; out['why']=L.get('why',''); L.get('left') and out.__setitem__('left',L['left'])
    return out,bad

def town(k):
    """a town that no scholar was in before: its names and place, as merge.py and make.py write them"""
    from cities import CITY; from extra import EXTRA; from towns import TOWNS
    v=TOWNS.get(k) or EXTRA.get(k) or (*CITY[k][:2],load('coords.json')[k]); return dict(lon=round(v[2][0],3),lat=round(v[2][1],3),en=v[1],ar=v[0])
def put(P,DET,EV,short,name):
    """together.py: the settled lives in place of the estimated ones. short: a citation as the card writes it; name: a town's English name"""
    left={}
    by={p['i']:p for p in P}
    for i,L in load('lives.json').items():
        p=by[int(i)]; n=p['n']; S=L['stops']; row=[]; det={}; lines=[]; at=[]
        for k,s in enumerate(S):
            y=s['from']; same=[j for j,x in enumerate(S) if x['from']==y]; v=round(y+same.index(k)/len(same),2); at.append(y if v==y else v)
        for k,s in enumerate(S):
            a=at[k]; z=at[k+1] if k+1<len(S) else p['d']+1; w=s['when']; y=s['from']
            lab=f'about {y}' if w=='about' else '' if w=='estimate' else str(y) if z<=y+1 else f'from {y}'
            its=[dict(x,q=[dict(q,at=short(q['at'])) for q in x['q']]) if x.get('q') and 's' in p['t'] else dict(x) for x in s['items']]   # cards of the Shafi'i list name the books short
            if w=='estimate' and len(S)>1: its.append(dict(note='The books give no years here, so the map estimates them.'))
            q=next((short(x['at']) for t in its for x in t.get('q',[])),'')
            row.append([s['city'],a,z,int(w=='dated'),lab,q]); det[str(k)]=its; en=name(s['city'])
            lines.append(s['say'] or (f'{n} in {en}.' if k==0 else f'Then {en}, by estimate.' if w=='estimate' else f'{n} comes to {en}.'))
        old=DET[int(i)]; p['s']=row; p['l']=lines; left[p['i']]=set(L.get('left',{}))
        if L.get('born'): p['b']=L['born']['y']; p['on']=min(max(11,p['b']+20),p['d']-1); p.pop('ba',None); L['born']['about'] and p.__setitem__('ba',1); old={**old,'born':L['born']['items']}; p['bq']=short(L['born']['items'][0]['q'][0]['at'])
        if p.get('b') is None: p['on']=int(row[0][1])   # no birth year: he counts from the first stop the books support
        elif p.get('on') is not None: p['on']=max(p['on'],int(row[0][1]))
        v=L['seen']; p.pop('v',None); v and p.__setitem__('v',v)
        if not v: p.pop('vq',None)
        if 'dc' in p: p['dc']=S[-1]['city']
        DET[int(i)]={**det,**{k:x for k,x in old.items() if not k.isdigit()}}
        mine=[e for e in EV if e['i']==int(i)]; w=max([e['w'] for e in mine],default=p['w']); EV[:]=[e for e in EV if e['i']!=int(i)]
        for e in mine:
            if 'passes away' in e['say']: EV.append(dict(e,c=S[-1]['city']))
        for s,r in zip(S,row):
            if s['when']=='dated' and s['say']: EV.append(dict(t=r[1],c=r[0],i=int(i),w=w,say=s['say']))
    return left

if __name__=='__main__':
    t=open('../index.html',encoding='utf8').read(); I=json.JSONDecoder().raw_decode(t[t.index('{"k":[{'):])[0]; P={p['i']:p for p in I['p']}; D=load('../detail.json')
    C={*load('coords.json'),*I['c']}; from towns import TOWNS; from extra import EXTRA; C|={*TOWNS,*EXTRA}
    act,f=sys.argv[1:3]; new=load(f); have=load('lives.json') if os.path.exists('lives.json') else {}; n=0
    for i,L in new.items():
        if not i.isdigit(): continue
        out,bad=frozen(int(i),L,P,D,C); n+=len(bad); print(('BAD ' if bad else 'ok  ')+i,P[int(i)]['n'],*bad,sep='\n     ' if bad else ' ')
        if act=='add' and not bad: have[i]=out
    if act=='add': json.dump(dict(sorted(have.items(),key=lambda x:int(x[0]))),open('lives.json','w',encoding='utf8',newline='\n'),ensure_ascii=False,indent=1)
    print('BAD',n,'|',len(have),'lives in lives.json')
