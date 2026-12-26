# the seven books -> source/shafii/out/entries.json: one record per biography, with volume and page
import re,sys,json,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.stdout.reconfigure(encoding='utf8')
D='source/shafii/'
BOOK=dict(shirazi='shirazi',salah='salah2',subki='subki2',isnawi='isnawi',kathir='kathir',mulaqqin='mulaqqin',shuhba='shuhba2')
HEAD=dict(shirazi=r'### \$+',salah=r'### \$',subki=r'### \$(?:BIO_\w+\$|DIC_\w+\$)?|### \$BIO',isnawi=r'### \$',kathir=r'### \$',mulaqqin=r'### \$+(?: ?DIC_NIS\$)?',shuhba=r'### \$')
PG=re.compile(r'PageV(\d+)P(\d+)')
def clean(s):
    s=re.sub(r'\n~~',' ',s); s=re.sub(r'\bms\d+\b|~:\w+:|</?span[^>]*>',' ',s); s=re.sub(r'\n# ?','\n',s)
    return re.sub(r'[ \t]+',' ',s)
out=[]
for f,src in BOOK.items():
    b=open(D+src+'.txt',encoding='utf8').read().partition('#META#Header#End#')[2]
    if f=='salah':   # this copy marks an entry only as "( 12 - name [ born - died ] )"; the years in brackets are the modern editor's
        cnt=[0]
        def hd(m):   # the printed number when it runs on from the last one, else the next in line
            v=int(m[1]) if m[1] else 0; cnt[0]=v if cnt[0]<v<=cnt[0]+4 else cnt[0]+1; return '### $ %d - %s'%(cnt[0],re.sub(r'\n~~',' ',m[2]))
        b=re.sub(r'^# (?:\| )?\(? ?(?:(\d+) ?-? ?)?([^\n\[\d]{3,60}(?:\n~~[^\n\[]{0,40})?\[ (?=[^\]\n]*[\d]{3})[^\]\n]{5,30}\] ?\)?)',hd,b,flags=re.M); b=re.sub(r' ?\| ?',' ',b.replace('\n# |','\n#'))
        b=re.sub(r'^# (2[0-7]\d) ?- ?(?=[^\n]{3,50}$)',r'### $ \1 - ',b,flags=re.M)
    if f in('subki','isnawi','shuhba'):   # a heading glued to the page marker before it
        have={int(x) for x in re.findall(r'^### \$(?:\w+\$)? *(\d+)',b,re.M)}
        b=re.sub(r'(PageV\d+P\d+)(?:\n~~| )(\d+)( )',lambda m:f'{m[1]}\n### $ {m[2]} ' if int(m[2]) not in have and int(m[2])-1 in have else m[0],b)
    if f=='shirazi':
        a=b.index('### || - 1 - فقهاء الشافعية'); z=b.index('### || - 2 - فقهاء الحنفية'); pre=b[:a]; tail=b[z:]; b=b[a:z]+(PG.search(tail)[0])
    cuts=[m.start() for m in re.finditer(r'^### ',b,re.M)]+[len(b)]; sec='';sub='';n=0
    for x,y in zip(cuts,cuts[1:]):
        t=b[x:y]; line,_,rest=t.partition('\n')
        if line.startswith('### |') :
            h=clean(line.lstrip('#| ')).strip()
            if line.startswith('### |||') and f=='mulaqqin' or f in('isnawi',): sub=h
            elif line.startswith('### ||'): sub=h
            else: sec=h; sub=''
            if f!='shirazi' or len(rest.strip())<40: 
                if len(rest.strip())<200 or f not in ('shirazi','isnawi'): continue
        m=re.match(r'### (?:\$+(?:\w+\$)?|\|+) *(.*)',line); head=m[1] if m else line
        k=re.match(r'\(? *(\d+)',re.sub(r'\bms\d+\b','',head)); num=int(k[1]) if k else None
        pages=[]; q=PG.search(b,x)
        pos=x
        while q:
            v=(int(q[1]),int(q[2])); 
            if v!=(0,0) and (not pages or pages[-1]!=v): pages.append(v)
            if q.start()>=y: break
            q=PG.search(b,q.end())
        n+=1
        body=clean(t.replace('### ','',1)); body=re.sub(r'^[|$]+(?:\w+\$)?','',body)
        ed=None
        if f=='salah':
            m=re.search(r'\[([^\]\n]*\d[^\]\n]*)\] ?\)?',body[:200]); ed=re.sub(r'\s+','',m[1]) if m else None; body=re.sub(r'\[[^\]\n]*\d[^\]\n]*\] ?\)?','',body,count=1) if m else body
        out.append(dict(b=f,ed=ed,k=n,num=num,sec=sec,sub=sub,p=pages[0] if pages else None,pl=pages[-1] if pages else None,raw=body.strip()))
json.dump(out,open(D+'out/entries.json','w',encoding='utf8'),ensure_ascii=False)
c=collections.Counter(e['b'] for e in out); print(c,sum(c.values()))
for f in BOOK: 
    e=[x for x in out if x['b']==f]; w=[len(PG.sub('',x['raw']).split()) for x in e]; print(f,len(e),'words',sum(w),'median',sorted(w)[len(w)//2],'max',max(w),'numbered',sum(x['num'] is not None for x in e))
