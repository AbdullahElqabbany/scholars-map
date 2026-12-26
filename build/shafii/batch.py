# people + entries -> source/shafii/read/in/bNN.txt, one file per reader.   batch.py [words per file] [people numbers for a trial file]
import json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.stdout.reconfigure(encoding='utf8'); sys.path.insert(0,'shafii'); sys.dont_write_bytecode=True
from names import years
O='source/shafii/out/'; E=json.load(open(O+'entries3.json',encoding='utf8')); P=json.load(open(O+'people2.json'))['people']; CL=json.load(open(O+'classes.json'))
KEY=re.compile('توف[يى]|مات|وفات|ولد|مولد|قتل|استشهد|رحل|قدم|سكن|استوطن|انتقل|نزيل|نزل|أقام|اقام|ولي|ولى|تولى|درس|تفقه|الفقه عن|دخل|عاد إلى|رجع إلى|خرج إلى|سافر|حج|جاور|قضاء|قاضي|خطيب|بالنظامية|سنة|شيخنا|أجاز ل|والدي|الوالد|من أهل|نشأ|اجتمع')
def clean(i):
    t=re.sub(r'PageV\d+P\d+|DIC_NIS\$|---',' ',E[i]['raw']); return re.sub(r'[ \t]+',' ',re.sub(r'\s*\n\s*','\n',t)).strip()
LIFE=re.compile('توف[يى]|مات\\b|موته|وفات|ولد\\b|ولدت?ه?\\b|مولد|ولادت|قتل|استشهد|دفن|لقي ربه|قضى نحبه')
MOVE=re.compile('رحل|قدم|سكن|استوطن|انتقل|نزيل|نزل|أقام|اقام|ولي|ولى|تولى|درس|تفقه|الفقه|دخل|عاد|رجع|خرج|سافر|توجه|جاور|قضاء|خطيب|بالنظامية|شيخنا|أجاز ل|والدي|من أهل|نشأ|اجتمع')
YEAR=re.compile('سنة|عام ')
def units(t):
    """lines, and long lines cut at commas and full stops into runs of 12 to 45 words"""
    for l in t.split('\n'):
        w=l.split()
        if len(w)<=60: yield l,'\n'; continue
        cur=[]
        for x in w:
            cur.append(x)
            if len(cur)>=45 or len(cur)>=12 and x[-1] in '.،,؛:': yield ' '.join(cur),' '; cur=[]
        if cur: yield ' '.join(cur),'\n'
        else: yield '','\n'
def trim(i,cap=430):
    """a long entry keeps its opening, then what tells of birth, passing and dated moves, then other moves, as far as the cap allows"""
    t=clean(i)
    if len(t.split())<=cap: return t
    U=[u for u in units(t)]; n=[len(u.split()) for u,_ in U]; keep=set(); tot=0
    def add(k,top):
        nonlocal tot
        if 0<=k<len(U) and k not in keep and tot+n[k]<=top: keep.add(k); tot+=n[k]
    for k in range(len(U)):
        if tot>=130: break
        add(k,175)
    verse=lambda k:'%' in U[k][0] or ' ... ' in U[k][0] or re.search('أخبرنا|حدثنا|أنبأنا',U[k][0])
    own=lambda k:LIFE.search(U[k][0]) and (YEAR.search(U[k][0]) or k+1<len(U) and YEAR.search(U[k+1][0][:60])) and not re.search('أخبرنا|حدثنا|أنبأنا',U[k][0])
    L=[k for k in range(len(U)) if own(k)]
    if len(L)>9: L=L[:5]+L[-4:] if len(L)<40 else L[:7]
    for k in L:
        add(k,cap+90)
        if not YEAR.search(U[k][0]): add(k+1,cap+90)
    for test in (lambda k:MOVE.search(U[k][0]) and YEAR.search(U[k][0]), lambda k:MOVE.search(U[k][0])):
        for k in range(len(U)):
            if tot>cap: break
            if test(k) and not verse(k): add(k,cap+30)
    if not {v for k,v,h in years(' '.join(U[k][0] for k in sorted(keep))) if k=='d'}&set(E[i]['d']):   # never lose the year of passing itself
        for k in range(len(U)):
            if {v for kk,v,h in years(U[k][0]+' '+(U[k+1][0] if k+1<len(U) else '')) if kk=='d'}&set(E[i]['d']): keep|={k,min(k+1,len(U)-1)}; break
    out='';last=-1
    for k in sorted(keep):
        if k!=last+1: out=out.rstrip()+'\n[...]\n'
        out+=U[k][0]+U[k][1]; last=k
    return re.sub('\n+','\n',out.strip())+('' if last==len(U)-1 else '\n[...]')
def block(k):
    s=f'=== {k}\n'
    for i in sorted(P[k],key=lambda i:['shirazi','salah','subki','isnawi','kathir','mulaqqin','shuhba'].index(E[i]['b'])):
        c=CL.get(str(i)); s+=f"--- [{i}] {E[i]['b']}"+(f'   class: {c[0]} to {c[1]}' if c else '')+f'\n{trim(i)}\n'
    return s+'\n'
if __name__=='__main__':
    os.makedirs('source/shafii/read/in',exist_ok=True); os.makedirs('source/shafii/read/out',exist_ok=True)
    if len(sys.argv)>2: open('source/shafii/read/in/pilot.txt','w',encoding='utf8').write(''.join(block(int(k)) for k in sys.argv[2:])); sys.exit()
    W=int(sys.argv[1]); cur=[];n=0;f=0;tot=0
    def flush():
        global cur,n,f
        if cur: f+=1; open(f'source/shafii/read/in/b{f:03d}.txt','w',encoding='utf8').write(''.join(cur)); cur=[];n=0
    for k,g in enumerate(P):
        if all(E[i]['ref'] for i in g): continue
        b=block(k); w=len(b.split()); tot+=w
        if n+w>W or len(cur)>=55: flush()
        cur.append(b); n+=w
    flush(); print(f,'files',tot,'words')
