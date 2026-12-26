# checks the readers' files against the texts.   check.py [name of one file] [2 for the second read]
import json,re,sys,glob,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path[:0]=['shafii','.']; SECOND=sys.argv[2:]==['2']; sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from names import words,year,years,fold,U,T,H
from cities import CITY
from extra import EXTRA
O='source/shafii/out/'; PILOT=sys.argv[1:]==['pilot']; E=json.load(open(O+('entries2' if PILOT else 'entries3')+'.json',encoding='utf8')); P=json.load(open(O+('people' if PILOT else 'people2')+'.json'))['people']; CL=json.load(open(O+'classes.json'))
cl=lambda s:re.sub(r'\s+',' ',re.sub(r'PageV\d+P\d+|DIC_NIS\$|---',' ',s)).strip()
ROUGH=re.compile(r'(?:قبل|نحو|حدود|بضع|بعيد|قبيل|قريبا? من)\s+(?:سنة\s+|ال|من\s+)?\S+|تقريبا|بعد (?:سنة|الثلاث|الأربع|الخمس|الست|السبع)'); ALSO=re.compile('(?:وقيل|ويقال|وقال [^،.]{3,40}?)[: ]+(?:بل |إنه |مات |توفي |في |ولد )*سنة')
TX=[cl(e['raw']) for e in E]
def ys(q):
    """every year or part of a year that the quoted words can be read as"""
    w=words(q); r=set()
    for i in range(len(w)):
        for v in (w[i:],[w[i][1:]]+w[i+1:] if w[i][:1]=='و' else []):
            y=year(v) if v else None
            if y: r.add(y[0]); r.add(y[0]%100)
    return r
def check(files):
    bad=[]; tot=collections.Counter(); keys=collections.Counter(); yr=[]
    for f in files:
        L=json.load(open(f,encoding='utf8')); src=open('source/shafii/read/in/'+os.path.basename(f)[:-5]+'.txt',encoding='utf8').read()
        want=[int(x) for x in re.findall(r'^=== (\d+)$',src,re.M)]; seen={int(m[1]):m[2] for m in re.finditer(r'^--- \[(\d+)\][^\n]*\n(.*?)(?=^---|^===|\Z)',src,re.M|re.S)}; n=os.path.basename(f)[:-5]
        if [x['p'] for x in L]!=want: bad.append((n,'people differ',sorted(set(want)^{x['p'] for x in L})))
        for x in L:
            p=x['p']; g=set(P[p]); tot['people']+=1; no=set(x.get('not',[])); tot['with year']+=bool(x.get('died')); tot['with home']+=bool(x.get('homes')); tot['dated stay']+=bool(x.get('stays')); tot['no place']+=not(x.get('homes') or x.get('stays') or x.get('diedCity') or x.get('seen'))
            if no-g: bad.append((n,p,'not: strange entry',no-g))
            for k in('born','died','diedCity','homes','stays','seen','fiqh','knew'):
                for c in x.get(k,[]):
                    tot[k]+=1; e=c.get('e'); q=c.get('q','')
                    if e not in g or e in no: bad.append((n,p,k,'entry',e)); continue
                    if not q or cl(q) not in TX[e]: bad.append((n,p,k,e,'NOT FOUND',q)); continue
                    if not 1<len(q.split())<=32: bad.append((n,p,k,'length',len(q.split())))
                    y=c.get('y') if k in('born','died') else c.get('from') if k=='homes' or c.get('sure') else None
                    if y and not c.get('worked') and y not in ys(q) and y%100 not in ys(q): yr.append((n,p,k,y,q))
                    if k in('born','died') and not c.get('about') and ROUGH.search(q) and not c.get('worked'): yr.append((n,p,k,c['y'],'about?',q))
                    if c.get('q2') and cl(c['q2']) not in TX[e]: bad.append((n,p,k,e,'NOT FOUND',c['q2']))
                    if k=='stays' and not(c.get('say') and c.get('en') and c.get('from')): bad.append((n,p,'stay incomplete'))
                    if c.get('city') and c['city'] not in CITY and c['city'] not in EXTRA: keys[c['city']]+=1
            if x.get('about') and len(x['about'].split())>13: bad.append((n,p,'about too long'))
            if re.search("\u2013|\u2014|n't\\b|\\bdied\\b|\\bkilled\\b",json.dumps([x.get('about')]+[(s.get('say'),s.get('en')) for s in x.get('stays',[])],ensure_ascii=False)): bad.append((n,p,'wording'))
            # years of birth and passing the program sees in the text the reader had, and he did not record
            for e in g-no:
                if E[e]['ref'] or e not in seen: continue
                Y=years(seen[e])
                for k,key in(('d','died'),('b','born')):
                    got={c['y'] for c in x.get(key,[]) if c['e']==e}; have=[v for kk,v,h in Y if kk==k and v>90]
                    miss=[v for v in dict.fromkeys(have) if v not in got]
                    if miss and (not got or len(miss)<3): yr.append((n,p,'not recorded' if got else 'NOTHING RECORDED',key,e,E[e]['b'],miss))
    return tot,bad,yr,keys
if __name__=='__main__':
    F=sorted(glob.glob('source/shafii/read/'+('out2/' if SECOND else 'out/')+(sys.argv[1] if len(sys.argv)>1 else 'b*')+'.json')); t,b,y,k=check(F)
    print(dict(t)); print('BAD',len(b)); [print('  ',x) for x in b[:60]]; print('YEARS TO LOOK AT',len(y)); [print('  ',x) for x in y[:70]]; print('NEW KEYS',dict(k))
