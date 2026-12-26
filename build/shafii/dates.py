# ../dates.html: the order of the books, how it was found, and every date they differ on, with the words of each book. Runs after together.py
import json,os,re,sys,html,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path[:0]=['shafii','.']; sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from settle import RANK,NAMES
h=html.escape; S=json.load(open('source/shafii/index.json',encoding='utf8')); page=open('../index.html',encoding='utf8').read()
D=json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>',page,re.S)[1].replace('<\\/','</')); T=json.load(open('../detail.json',encoding='utf8'))
TITLE=dict(dhahabi=('Tadhkirat al-Huffaz',748),salah=("Tabaqat al-Fuqaha' al-Shafi'iyyah",643),subki=("Tabaqat al-Shafi'iyyah al-Kubra",771),isnawi=("Tabaqat al-Shafi'iyyah",772),shuhba=("Tabaqat al-Shafi'iyyah",851),kathir=("Tabaqat al-Shafi'iyyin",774),mulaqqin=("al-'Iqd al-Mudhhab",804),shirazi=("Tabaqat al-Fuqaha'",476))
def items(L):
    r=''
    for x in L:
        if x.get('say'): r+=f'<p class="say">{h(x["say"])}</p>'
        for q in x.get('q',[]): r+=f'<p class="ar" lang="ar">{h(q["ar"])}</p>'
        for q in x.get('q',[]): r+=f'<p class="at">{h(q["at"])}</p>'
        if x.get('note'): r+=f'<p class="at">{h(x["note"])}</p>'
    return r
OTHER=re.compile(r'Another date: (.*) AH')
def differ():
    for p in D['p']:
        for part,y,ab,c in (('born',p.get('b'),p.get('ba'),p.get('bq')),('end',p['d'],p.get('da'),p['dq'])):
            L=T[str(p['i'])].get(part) or []; o=[m[1] for x in L if (m:=OTHER.match(x.get('say') or ''))]
            if o and ', other dates' in (c or ''): yield p,part,('about ' if ab else '')+str(y),c.split(', other dates')[0],o,L
ROWS=sorted(differ(),key=lambda r:(r[0]['d'],r[0]['n'],r[1]=='end')); BY=collections.OrderedDict()
for r in ROWS: BY.setdefault((r[0]['d']-1)//100,[]).append(r)
def row(r):
    p,part,y,c,o,L=r
    return f'<details class="d"><summary><b>{h(p["n"])}</b><span>{"Born" if part=="born" else "Passes away"} {y}, {h(c)}</span><span class="o">Also given: {h(", ".join(o))}</span></summary><div>{items(L)}<p><a href="./#{p["i"]}">See on the map</a></p></div></details>'
def cent(k): n=k+1; return f"{n}{'th' if 10<n%100<14 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')} century"
order=''.join(f'<li><div><b>{h(NAMES[b])}</b><small>{h(TITLE[b][0])}. He passed away in {TITLE[b][1]} AH.</small></div><span>{S["count"][b][1]} of {S["count"][b][0]}</span></li>' for b in RANK)
z=next(r for r in ROWS if r[0]['n']=="al-Za'farani" and r[1]=='end')
t=open('shafii/dates.template.html',encoding='utf8').read()
for k,v in dict(ORDER=order,EXAMPLE=items(z[5]),YEAR=z[2],DATES=str(len(ROWS)),PEOPLE=str(len({r[0]['i'] for r in ROWS})),LIST=''.join(f'<details class="c"><summary>{cent(k)} <small>{len(v)}</small></summary>{"".join(map(row,v))}</details>' for k,v in BY.items())).items():
    assert '{{'+k+'}}' in t,k; t=t.replace('{{'+k+'}}',v)
assert '{{' not in t; open('../dates.html','w',encoding='utf8',newline='\n').write(t)
print(len(ROWS),'dates the books differ on, for',len({r[0]['i'] for r in ROWS}),'scholars;',len(t.encode())//1024,'KB')
