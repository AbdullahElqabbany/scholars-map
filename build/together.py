# the hadith scholars (merge.py), the Shafi'i scholars (shafii/make.py) and the men of the chains of the Quran (quran/make.py) on one map -> ../index.html and ../detail.json
# Every scholar carries a tag for each list he is on: h hadith, s Shafi'i, q Quran. A new list needs a letter in KINDS and its own part below.
import json,os,re,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=['.']; sys.dont_write_bytecode=True; from story import tell; sys.stdout.reconfigure(encoding='utf8')
load=lambda f:json.load(open(f,encoding='utf8')); read=lambda f:open(f,encoding='utf8').read()
KINDS=[dict(i='h',n='Hadith',s='hadith'),dict(i='s',n="Shafi'i",s="Shafi'i"),dict(i='q',n='Quran',s='Quran')]   # s: inside a sentence
H=load('source/index.json'); HD=load('source/detail.json'); S=load('source/shafii/index.json'); SD=load('source/shafii/detail.json'); both={int(k):v for k,v in S['both'].items()}   # Shafi'i number -> hadith number
FIVE={int(p['i']) for p in H['p'] if p['w']==99999}   # Malik, al-Shafi'i, Ahmad, al-Bukhari and Muslim, read by hand from five books
SHORT={"Tadhkirat al-Huffaz":'al-Dhahabi',"Siyar A'lam al-Nubala'":'Siyar'}
def short(at):
    m=re.fullmatch(r'(.+), vol\. (\d+), p\. (\d+)',at); return f"{SHORT.get(m[1],m[1])} {m[2]}:{m[3]}" if m else at.split(',')[0]
first=lambda items:next((short(q['at']) for x in items for q in x.get('q',[])),'')
P=[];DET={};EV=[]; new=lambda i:both.get(i,10000+i); kept={p['i'] for p in S['p']}; ours={h for s,h in both.items() if s in kept and h not in FIVE}   # on both lists, and settled with the Shafi'i books
tag={h:'hs' for h in both.values()}
for p in H['p']:
    i=p['i']
    if i in ours: continue
    d=HD[str(i)]; q=dict(p,t=tag.get(i,'h'))
    if d['0'][0].get('say','').startswith('Birth:'):   # the birth gets its own row, as on the Shafi'i side
        b=d['0'].pop(0); q['bq']=first([b]); d={'born':[{k:v for k,v in b.items() if k!='say'}],**d}
        if not d['0']: d['0']=[dict(note='The book gives no years here, so the map estimates them.')]
    q['s']=[[*s[:5],first(d[str(k)])] for k,s in enumerate(p['s'])]; q['dq']=first(d['end']); P.append(q); DET[i]=d
size=H['star']/S['star']; hw={p['i']:p['w'] for p in H['p']}   # the two lists measure a scholar's weight differently
W={}
for p in S['p']:
    i=new(p['i'])
    if i in FIVE: continue
    W[i]=max(round(p['w']*size),hw.get(i,0)); P.append(dict(p,i=i,t='hs' if p['i'] in both else 's',w=W[i])); DET[i]=SD[str(p['i'])]
EV=[e for e in H['ev'] if e['i'] not in ours]+[dict(e,i=new(e['i']),w=round(W[new(e['i'])]*(1 if 'passes away' in e['say'] else 1.15))) for e in S['ev'] if new(e['i']) not in FIVE]
import lives; LEFT=lives.put(P,DET,EV,lambda at:short(at),lambda k:(H['c'].get(k) or S['c'].get(k) or lives.town(k))['en'])   # lives settled by hand, over the estimates
# the men of the chains of the Quran. One who was on the map keeps his stops; Ghayat al-Nihayah adds what he is in the chains, towns that were not on his card, and its own year where that differs
Q=load('source/quran/index.json'); QD=load('source/quran/detail.json'); by={p['i']:p for p in P}; book=lambda at:re.sub(r'[ ,:\d]+$','',at.split(', ')[0])
for i,a in Q['add'].items():
    i=int(i); p=by[i]; d=DET[i]; p['t']+='q'; p['o']=(p['o'].rstrip().rstrip('.')+'. ' if p['o'].strip() else '')+a['o'].rstrip('.')+'.'; have={s[0] for s in p['s']}|set(p.get('v',[]))
    for c,x in a['seen']:
        if c in have: continue
        have.add(c); p.setdefault('v',[]).append(c); d.setdefault('seen',[]).append(x); at=x['q'][0]['at']
        if at not in p.get('vq',''): p['vq']=(p['vq']+', ' if p.get('vq') else '')+at
    def other(k,cite,y,about,items):
        d[k]=[*d.get(k,[]),dict(items[0],say=f"Another date: {'about ' if about else ''}{y} AH")]
        if ', other dates' not in p[cite]: d[k].append(dict(note=f'The map keeps the year in {book(p[cite])}.',how=1)); p[cite]+=', other dates'
    e=a['end']; b=a['born']
    if e and e[0]!=p['d'] and not('after' in e[4] and 0<p['d']-e[0]<=20 or e[4]=='about' and abs(p['d']-e[0])<=10): other('end','dq',*e[:3])
    if b and p.get('b') is None and b[0]<=p['s'][0][1]: p['b']=b[0]; p['bq']=b[3]; d['born']=[b[2]]; b[1] and p.__setitem__('ba',1)
    elif b and p.get('b') is not None and b[0]!=p['b'] and p.get('bq'): other('born','bq',b[0],b[1],[b[2]])
for p in Q['p']: P.append(dict(p,t='q')); DET[p['i']]=QD[str(p['i'])]
EV+=Q['ev']
# every town on the hadith list's card is still on the joint one
gone=[(p['n'],sorted(k)) for p in H['p'] for k in [{s[0] for s in p['s']}-{x for q in P if q['i']==p['i'] for x in [s[0] for s in q['s']]+q.get('v',[])}-LEFT.get(p['i'],set())] if k]
if gone: print('TOWNS LOST IN THE JOIN',*gone,sep='\n  ')
# the Imam is always "Imam al-Shafi'i" in the map's own words, so his relatives and the titles of books are not taken for him
imam=lambda t:re.sub(r"(?<!Imam )(?<!Bakr )(?<!ibn )(?<!Idris )(?<!Manaqib )(?<!Musnad )(?<!Fada'il )al-Shafi'i(?!\w| al-)","Imam al-Shafi'i",t)
for p in P: p['o']=imam(p['o']); p['l']=[imam(s) for s in p['l']]
for e in EV: e['say']=imam(e['say'])
for d in DET.values():
    for x in (x for v in d.values() for x in v if x.get('say')): x['say']=imam(x['say'])
EV.sort(key=lambda e:(e['t'],-e['w'])); P.sort(key=lambda p:p['i'])
used={s[0] for p in P for s in p['s']}|{v for p in P for v in p.get('v',[])}; C={k:H['c'].get(k) or S['c'].get(k) or Q['c'].get(k) or lives.town(k) for k in sorted(used)}
end=max(p['d'] for p in P); left=H['left']+S['left']+sum(x['reason'].startswith('no') or x['reason']=='only passed through' for x in load('quran/left.json'))
idx={'k':KINDS,'p':P,'w':[],'c':C,'ev':EV,'open':450,'star':H['star'],'to':end,'left':left,'from':H['from']}
# the captions; every Arabic line behind them is looked up in the books again
HE={x['i']:x['text'] for x in load('source/entries.json')}; SE=load('source/shafii/out/entries3.json'); GR=load('source/shafii/out/people2.json')['people']; back={h:s for s,h in both.items()}; QE={x['no']:x['text'] for x in load('source/quran/entries.json')}; QN={m.get('map') or 20000+m['no']:m['no'] for m in load('quran/men.json')}; NASHR={i:' | '.join(x['q'] for x in load('quran/quotes.json') if x.get('i')==i) for i in {x.get('i') for x in load('quran/quotes.json')}}; clean=lambda t:re.sub(r'PageV\d+P\d+|DIC_NIS\$|---|~:\w+:|[\[\]]|\s+',' ',t)
def arabic(i):
    s=None if i>=20000 else i-10000 if i>=10000 else back.get(i); return clean(HE.get(i,''))+' | '+clean(QE.get(QN.get(i),''))+' | '+NASHR.get(i,'')+' | '+' | '.join(clean(SE[e]['raw']) for e in (GR[s] if s is not None else []))
idx['tale'],bad=tell(idx,KINDS,arabic); idx['tale']={k:[[*x[:1],imam(x[1]),*x[2:]] for x in v] for k,v in idx['tale'].items()}
if bad: print('CAPTIONS TO FIX',*bad,sep='\n  ')
if __name__=='__main__':
    ids=[p['i'] for p in P]; assert len(set(ids))==len(ids); assert all(str(e['i']).isdigit() and e['i'] in set(ids) for e in EV[:50])
    def honour(t):   # one form of the salutation everywhere
        t=re.sub(r"(Prophet|Messenger of Allah),? (?:may Allah bless him and (?:give|grant) him peace|peace be upon him),?",r"\1 ﷺ",t)
        t=re.sub(r"the Prophet's(?! ﷺ)(?! Mosque)(?! descendants)","the Prophet's ﷺ",t)
        return re.sub(r"(the Prophet|Messenger of Allah)(?=[.\"])",r"\1 ﷺ",t)
    dump=lambda o:honour(json.dumps(o,ensure_ascii=False,separators=(',',':'))); esc=lambda s:s.replace('</','<\\/')
    t=read('template.html').replace('/*DATA*/',esc(dump(idx))).replace('/*GEO*/',esc(read('geo.json'))).replace('/*RULE*/',esc(read('shafii/rulers.json'))).replace('/*EXT*/',esc(read('rulers/extent.json')))
    def swap(a,b):
        global t
        assert a in t,a; t=t.replace(a,b)
    swap('the scholars of hadith lived in, year by year, from 11 to END AH',f'the scholars of hadith, the Shafi\'i scholars and the people in the chains of the Quran lived in, year by year, from 11 to {end} AH'); swap('max="748"',f'max="{end}"')
    swap('placeholder="Scholar, city or path"','placeholder="Scholar or city"'); swap('Search for a scholar, a city or a path','Search for a scholar or a city')
    a,z=t.index('<dialog id="about">'),t.index('</dialog>'); n=lambda k:f"{sum(k in p['t'] for p in P):,}"
    t=t[:a]+read('about.html').replace('ALL',f'{len(P):,}').replace('HADITH',n('h')).replace('SHAFII',n('s')).replace('QURAN',n('q')).replace('MORE',f"{sum(len(p['t'])>1 for p in P)}").replace('LEFT',str(left)).rstrip()+t[z:]
    open('../index.html','w',encoding='utf8',newline='\n').write(t); open('../detail.json','w',encoding='utf8',newline='\n').write(dump(DET))
    print(len(P),'people: hadith',n('h'),"Shafi'i",n('s'),'Quran',n('q'),'on more than one list',sum(len(p['t'])>1 for p in P),'|',len(C),'places',len(EV),'events | to',end,'|',len(t.encode())//1024,'KB, detail',os.path.getsize('../detail.json')//1024,'KB | no citation',sum(not s[5] for p in P for s in p['s']),sum(not p.get('dq') for p in P))
