# Arabic helpers: spelling folded, years in words, name chains
import re
def fold(s):
    s=re.sub('[\u064b-\u065f\u0670\u0640]','',s); s=re.sub('[أإآٱ]','ا',s); return s.replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ء','')
U={'احدي':1,'احد':1,'واحد':1,'واحده':1,'اثنتين':2,'اثنين':2,'ثنتين':2,'اثني':2,'اثنتي':2,'ثنتي':2,'ثلاث':3,'ثلاثه':3,'اربع':4,'اربعه':4,'خمس':5,'خمسه':5,'ست':6,'سته':6,'سبع':7,'سبعه':7,'ثمان':8,'ثماني':8,'ثمانيه':8,'تسع':9,'تسعه':9}
T={'عشر':10,'عشره':10,'عشرين':20,'العشرين':20,'ثلاثين':30,'الثلاثين':30,'اربعين':40,'الاربعين':40,'خمسين':50,'الخمسين':50,'ستين':60,'الستين':60,'سبعين':70,'السبعين':70,'ثمانين':80,'الثمانين':80,'تسعين':90,'التسعين':90}
H={'مايه':100,'ماءه':100,'مايتين':200,'المايتين':200,'مييه':100,'ميه':100,'ثلاثمايه':300,'ثلثمايه':300,'ثلاثميه':300,'اربعمايه':400,'اربعميه':400,'خمسمايه':500,'خمسميه':500,'ستمايه':600,'ستميه':600,'سبعمايه':700,'سبعميه':700,'ثمانمايه':800,'ثمانميه':800,'ثمانيمايه':800,'ثمانيميه':800,'تسعمايه':900,'الثلاثمايه':300,'الاربعمايه':400,'الخمسمايه':500,'الستمايه':600,'السبعمايه':700,'مايتي':200,'المايه':100,'مئه':100,'مئتين':200}
CENT={3:300,4:400,5:500,6:600,7:700,8:800}
def year(tok):
    """a year in words from the start of a token list -> (year, tokens used, has the century)"""
    n=0;k=0;last=None;c=False;seen=False;prev_unit=False
    while k<len(tok):
        w=tok[k]; v=w[1:] if w[:1]=='و' and w not in U and w not in T and w not in H else w
        if v in('بتقديم','التاء','السين','اوله','المثناه','الموحده','بالتاء','بالسين','في','اوايل','اخر') and seen and k+1<len(tok) and v in('بتقديم',): k+=2; continue
        if v in H:
            h=H[v]
            if h==100 and prev_unit and last in {**CENT,9:900}: n=n-last+last*100   # "five hundred" written as two words
            else: n+=h
            c=True;seen=True;k+=1;prev_unit=False
            if h>100 or True:
                # nothing follows a century in a year
                break
        elif v in T:
            if T[v]==10: n+=10
            else: n+=T[v]
            last=None; prev_unit=False; seen=True;k+=1
        elif v in U: n+=U[v]; last=U[v]; prev_unit=True; seen=True;k+=1
        else: break
    return (n,k,c) if seen else None
def words(s):
    s=re.sub(r'PageV\d+P\d+',' ',s); s=re.sub(r'\([^()]{0,3}\)',' ',s); return re.findall('[\u0621-\u064a]+',fold(s))
DEATH=re.compile('^[وف]?(?:توفي|مات|وفاته|قتل|استشهد|موته|هلك|ماتت|توفيت|درج|شهيدا|وفاه)$'); BIRTH=re.compile('^[وف]?(?:ولد|مولده|ميلاده|ولدت|مولدها|ولادته)$')
def years(s,near=None):
    """every year the text ties to a death or a birth: [(kind, year, how)]"""
    w=words(s); out=[]; kind=None; at=-99; prev=None
    for i,x in enumerate(w):
        if DEATH.match(x): kind,at='d',i
        elif BIRTH.match(x): kind,at='b',i
        elif x in('سنه','عام','سنتي') and kind and i-at<=22:
            y=year(w[i+1:i+9])
            if not y: continue
            n,k,c=y
            how='or' if i and any(z in('قيل','وقيل','ويقال','او','يقال') for z in w[max(at,i-6):i]) else ''
            if not c or n<150:
                base=near or prev
                if base: 
                    n=n%100+base//100*100; 
                    how+='~'
                else: continue
            out.append((kind,n,how)); prev=n; at=i+k
    return out
NOT={'الشيخ','الامام','القاضي','الفقيه','الحافظ','العلامه','الاستاذ','السيد','الجليل','الكبير','الخطيب','الزاهد','ومنهم','منهم','فمنهم','الاديب','شيخنا','المعروف','الدين','ابو','ابي','ابا','بن','يعرف','من','في','الاصل','ثم','احد','صاحب','بعدها','المفتي','اقضي','القضاه','قاضي','الصالح','الورع','وله','كان','المحدث','المقري','الاصولي','المتكلم','النحوي','المفسر','الواعظ','الرييس','الوزير'}
def name(e):
    """the chain of names (own, father, grandfather...), kunyahs, and the nisbahs in the opening lines"""
    t=e['raw']; t=re.sub(r'^\(? *\d+ *(?:ms\d+)? *-? *','',t); w=words(t)[:70]
    j=[];i=0
    while i<len(w):
        x=w[i]
        if x in('عبد','عبيد') and i+1<len(w): j.append(x+w[i+1]); i+=2; continue
        if x in('ابو','ابي','ابا') and i+1<len(w):
            if w[i+1] in('عبد','عبيد') and i+2<len(w): j.append('ك:'+w[i+1]+w[i+2]); i+=3
            else: j.append('ك:'+w[i+1]); i+=2
            continue
        if x=='هبه' and i+1<len(w) and w[i+1]=='الله': j.append('هبهالله'); i+=2; continue
        j.append('بن' if x=='ابن' else x); i+=1
    ch=[]
    for i in range(len(j)-2):
        if j[i+1]=='بن' and j[i] not in('بن',) and (not j[i].startswith('ك:')) and (j[i] not in NOT) and not (j[i].startswith('ال') and j[i] not in('الحسن','الحسين','العباس','الفضل','القاسم','المظفر','المبارك','الربيع','الحارث','النعمان','المحسن','الموفق','الخضر','اليمان','الياس')):
            ch=[j[i]];k=i+1
            while k+1<len(j) and j[k]=='بن': 
                ch.append(j[k+1]); k+=2
                while k<len(j) and j[k] not in('بن',) and k+1<len(j) and j[k+1]=='بن' and len(ch)<4 and j[k].startswith('ك:'): k+=0; break
            break
    ku=[x for x in j[:32] if x.startswith('ك:')][:3]; ni=[x for x in j[:45] if x.startswith('ال') and x.endswith(('ي','يه')) and x not in NOT]
    lq=[j[i-1]+' الدين' for i in range(1,min(len(j),32)) if j[i]=='الدين']
    return dict(ch=ch[:9],ku=ku,ni=ni[:9],lq=lq[:2],w=j[:32])
