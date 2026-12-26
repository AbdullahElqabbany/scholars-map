# entries that hold two men, cut in two after the matching was done. Run once: the second part goes to the end of entries3.json, so nobody is renumbered.
#   cut.py try   -> prints where each entry would be cut
#   cut.py       -> entries3.json, people2.json and classes.json, and read/in/b093.txt onwards for the people touched, to be read twice
import json,re,sys,os,copy
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'shafii'); sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
O='source/shafii/out/'; E=json.load(open(O+'entries3.json',encoding='utf8')); D=json.load(open(O+'people2.json')); P=D['people']; CL=json.load(open(O+'classes.json')); TRY=sys.argv[1:]==['try']
NEW=len(P)   # the elder al-Wazzan (about 525), read together with his descendant of the same name (598)
CUT=[   # entry, first words of the second man's notice, his number
 (10,'ومنهم أبو علي الحسن بن محمد بن الصباح الزعفراني',3),(150,'( محمد بن عبد الله [ 321',174),(260,'( 154 - الحسن بن أحمد',394),(279,'( 174 - سهل بن محمد',266),(288,'( 184 - عبد الله بن عبدان',494),
 (358,'255 - القاسم بن علي',842),(553,'الحسن بن محمد بن العباس أبو على الزجاجى',2152),(1037,'وفي كتاب الطبقات الوسطى والصغرى',NEW),(1343,'الفضل بن محمد بن إبراهيم بن محمد بن إسماعيل الزيادي',1089),(1471,'مجرحة وعلمت الجبائية',1359),(2000,'وأما المؤيد عمر',593),
 (3121,'الربيع المرادي الربيع بن سليمان',11),(3288,'قال أبو إسحاق: ومنهم: أبو بشر',329),(3338,'وقال الشيخ أبو إسحاق في أهل هذه الطبقة',2049),(3490,'محمود بن القاسم ابن القاضي',680),(3692,'مجلي صحاب الذخائر',1086),
 (3823,'القاسم ابن الحافظ الكبير ثقة الدين',1328),(3856,'أبو بكر ابن الأمير الكبير نجم الدين أيوب',1397),(3931,'إسماعيل بن أبي البركات هبة الله',1567),(4072,'ولهم أبو زرعة آخر',464),(4087,'الحسن بن الحبيب الدمشقى',166),
 (4155,'أبو نصر بن عبد الله الشيرازى',2052),(4388,'ولده قاضى القضاة محيى الدين',1495),(5303,'وولده أبو بكر أحمد القاضى الأشرف',1549),(5512,'وولده علاء الدين عبدى',1797),
 (5643,'وفى رجب سنة ثلاثا وسبعين',1921),(5643,'وفى عصر يوم الثلاثاء سابع ذى الحجة',1886),(946,'أبو بكر الصيدلاني',2145),(5627,'وأخوه زين الدين عبد الله قاضى القدس',1839),(5627,'ومنها محمد بن إدريس نجم الدين',1721),(5693,'وكان والده إماما عالما صالحا',1739),
 (5673,'وابن عمه أبو البقاء الإمام',1933),(5673,'وولده بدر الدين مات تاسع شوال',1919),(5673,'وولد ولده أبو الفتح محمد',1831),(2480,'وكان له أخ يقال له: أبو حفص عمر',1085),(2480,'ولد عبد الله، سنة إحدى',895),(4970,'وولده يحيى أبو طاهر',893),
 (6174,'الحسن بن سفيان بن عامر',103),(6931,'الحسن بن عبد الرحمن بن الحسن بن محمد بن إبراهيم بن عبد الله بن العباس',621)]
MOVE=[(3826,2186,2187),(3020,853,2171),(4488,853,2171),(6397,853,2171),(2327,929,927),(3612,119,NEW),(5093,119,NEW),(2480,895,898)]   # an entry that describes another man
OUT=[(1976,615)]                                                                         # not this man, nor anyone else on the list
if any('cut' in e for e in E): sys.exit('already cut')
P.append([])
own={i:k for k,g in enumerate(P) for i in g}; touched=set()
for i,q,p in CUT:
    t=E[i]['raw']; m=re.search(r'\s+'.join(map(re.escape,q.split())),t); assert m and m.start()>60,(i,q); at=m.start()
    a,b=t[:at].rstrip(),t[at:]
    if TRY: print(i,'person',own[i],'|',re.sub(r'\s+',' ',a[-70:]),' ||| ',re.sub(r'\s+',' ',b[:80]),'-> person',p); continue
    n=len(E); x=copy.deepcopy(E[i]); m2=re.search(r'PageV(\d+)P(\d+)',b); here=[int(m2[1]),int(m2[2])] if m2 else list(E[i]['pl'])   # a marker stands at the end of its page
    x.update(i=n,raw=b,cut=i,num=None,p=here); E[i].update(raw=a,cut=n,pl=here)
    from names import years
    for e in(E[i],x): e['d']=sorted({v for k,v,h in years(re.sub(r'PageV\d+P\d+',' ',e['raw'])) if k=='d'})
    E.append(x); P[p].append(n); touched|={own[i],p}
    if str(i) in CL: CL[str(n)]=CL[str(i)]
for i,a,b in MOVE:
    assert i in P[a]; touched|={a,b}
    if not TRY: P[a].remove(i); P[b].append(i)
for i,a in OUT:
    assert i in P[a]; touched.add(a)
    if not TRY: P[a].remove(i)
if TRY: sys.exit()
json.dump(E,open(O+'entries3.json','w',encoding='utf8'),ensure_ascii=False); json.dump(D,open(O+'people2.json','w')); json.dump(CL,open(O+'classes.json','w'))
import batch; batch.E,batch.P,batch.CL=E,P,CL
cur='';f=92; T=[k for k in sorted(touched) if not all(E[i]['ref'] for i in P[k])]
for k in T:
    b=batch.block(k)
    if len((cur+b).split())>7500 and cur: f+=1; open(f'source/shafii/read/in/b{f:03d}.txt','w',encoding='utf8').write(cur); cur=''
    cur+=b
f+=1; open(f'source/shafii/read/in/b{f:03d}.txt','w',encoding='utf8').write(cur); print(len(T),'people touched,',f-92,'files')
