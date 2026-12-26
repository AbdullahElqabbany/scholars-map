# -*- coding: utf-8 -*-
import json,re,sys,importlib.util
sys.dont_write_bytecode=True
SRC,OUT=sys.argv[1],sys.argv[2]
sp=importlib.util.spec_from_file_location('stays',sys.argv[3]); st=importlib.util.module_from_spec(sp); sp.loader.exec_module(st)
ENT=json.load(open(SRC+'/ent/all.json',encoding='utf8'))
BOOK={'siyar':("Siyar A'lam al-Nubala'",'al-Dhahabi'),'tb':('Tarikh Baghdad','al-Khatib al-Baghdadi'),'ti':('Tarikh al-Islam','al-Dhahabi'),
      'td':('Tarikh Dimashq',"Ibn 'Asakir"),'tadh':('Tadhkirat al-Huffaz','al-Dhahabi')}
DROP=re.compile('[\u064b-\u0652\u0640]')
def bare(s):
    out=[];ix=[]
    for i,c in enumerate(s):
        if DROP.match(c): continue
        out.append('ا' if c in 'أإآ' else c); ix.append(i)
    return ''.join(out),ix
CACHE={}
bad=[]
def quote(who,book,a,b,owner=None):
    who=owner or who
    key={'td':'td','tb':'tb','ti':'ti'}.get(book,book)
    for f,t in ENT[who]:
        if not f.startswith(key): continue
        if who=='ahmad' and f.startswith('tadh') and 'احمد بن حنبل' not in bare(t[:200])[0]: continue
        k=id(t)
        if k not in CACHE: CACHE[k]=bare(t)
        B,ix=CACHE[k]; i=B.find(a)
        if i<0: continue
        if b.startswith('@'): j=B.find(b[1:],i+len(a)) ; L=len(b)-1
        else: j=B.find(b,i+max(0,len(a)-len(b))); L=len(b)
        if j<0 or j-i>900: bad.append((who,book,a,'end not found',b)); return None
        s=t[ix[i]:ix[min(j+L,len(ix)-1)]]
        pg=re.search(r'PageV(\w+?)P(\d+)',t[ix[i]:]); v,p=(pg[1],int(pg[2])) if pg else ('XX',0)
        s=re.sub(r'PageV\w+?P\d+',' ',s); s=re.sub(r'\s*[\(\[]\d+[\)\]]','',s); s=s.replace('#',' ').replace('-صلى الله عليه وسلم-','صلى الله عليه وسلم')
        s=re.sub(r'\s+',' ',s).strip(); s=re.sub(r'\s+([،.؛:؟!])',r'\1',s).strip(' ،:-')
        r=dict(ar=s,book=BOOK[book][0],by=BOOK[book][1])
        if v=='XX' and book=='siyar' and who=='muslim': v,p='12',580   # last page of the entry, marker sits in the next one
        if v.isdigit() and int(v): r['at']=f'vol. {int(v)}, p. {p}'
        else: r['at']='entry on '+next(x['name'] for x in st.PEOPLE if x['id']==who)
        return r
    bad.append((who,book,a,'start not found','')); return None
U={'احدى':1,'اثنتين':2,'ثلاث':3,'اربع':4,'خمس':5,'ست':6,'سبع':7,'ثمان':8,'ثماني':8,'تسع':9}
T={'عشرين':20,'ثلاثين':30,'اربعين':40,'خمسين':50,'ستين':60,'سبعين':70,'ثمانين':80,'تسعين':90}
def years(s):
    B=bare(s)[0]; r=set()
    for m in re.finditer(r'(?:سنة|في سنة) (\w+)(?: (\w+))?',B):
        w,x=m[1],(m[2] or '')
        if w in T: r.add(T[w]); continue
        if w=='عشر': r.add(10); continue
        if w in('مائتين','مايتين'): r.add(0); continue
        if w in U:
            if x.startswith('عشرة'): r.add(10+U[w])
            elif x.startswith('و') and x[1:] in T: r.add(U[w]+T[x[1:]])
            else: r.add(U[w])
    return r
def conv(who,d,fields):
    o={k:d[k] for k in fields if d.get(k) not in (None,'')}
    o['q']=[x for x in (quote(who,*q) for q in d['q']) if x]
    return o
people=[]; warn=[]
for p in st.PEOPLE:
    w=p['id']; o={k:p[k] for k in('id','name','full','ar','born','died','about')}
    o['stays']=[conv(w,s,('c','a','b','sure','say','en','note')) for s in p['stays']]
    o['moments']=[conv(w,m,('t','c','sure','say','en','note','w')) for m in p['moments']]
    o['death']=conv(w,p['death'],('t','c','sure','say','en','note'))
    o['gaps']=[conv(w,g,('a','b','say','en','note')) for g in p['gaps']]
    # check: times in order, inside the lifetime, never two places at once
    last=p['born']-0.01
    for s in o['stays']:
        if not (last<=s['a']<s['b']<=p['died']+1e-6): bad.append((w,'order',s['c'],s['a'],s['b']))
        last=s['b']
    for s in o['stays']+o['moments']+[o['death']]:
        if s['sure']:
            ys=set().union(*[years(q['ar']) for q in s['q']]) if s['q'] else set()
            want={int(s['t'])%100} if 't' in s else {y%100 for y in range(int(s['a']),int(s['b'])+1)}
            if not ys&want: warn.append((w,s.get('a',s.get('t')),s['c'],'quote years',sorted(ys)))
    for m in o['moments']+[o['death']]:   # a moment must happen where the map has him, and his companion too
        for who in [w]+([m['w']] if m.get('w') else []):
            P=next(x for x in st.PEOPLE if x['id']==who)
            if not any(s['a']-1e-6<=m['t']<=s['b']+1e-6 and s['c']==m['c'] for s in P['stays']): bad.append((w,'moment off the map',m['t'],m['c'],who))
    people.append(o)
gz={}
for x in json.load(open(SRC+'/src/places.json',encoding='utf8'))['features']:
    a=x['properties']['althurayyaData']; gz.setdefault((a['names']['ara']['common'],a['top_type']!='regions'),x['geometry']['coordinates'])
cities={}
for k,(ar,en,rank) in st.CITIES.items():
    xy=[34.8917,32.5000] if ar is None else gz.get((ar,True)) or gz[(ar,False)]
    if k=='gaza': xy=[34.45664,31.49664]
    cities[k]=dict(en=en,rank=rank,x=round(xy[0],3),y=round(xy[1],3))
NAMES={'fustat':'الفسطاط','bukhara':'بخارى','qaysariyyah':'قيسارية'}
for k,v in cities.items(): v['ar']=NAMES.get(k,st.CITIES[k][0])
links=[dict(teacher=l['teacher'],student=l['student'],where=l['where'],en=l['en'],note=l.get('note',''),q=[quote(l['entry'],*q) for q in l['q']]) for l in st.LINKS]
json.dump(dict(people=people,cities=cities,links=links),open(OUT,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('stops',sum(len(p['stays']) for p in people),'dated',sum(s['sure'] for p in people for s in p['stays']),'moments',sum(len(p['moments'])+1 for p in people))
print('BAD',*bad,sep='\n  '); print('YEAR NOT IN QUOTE',*warn,sep='\n  ')
