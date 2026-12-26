# the towns the readers added, with candidate positions from al-Thurayya; the choice goes by eye into towns.py
import json,sys,re,glob,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.stdout.reconfigure(encoding='utf8'); sys.path[:0]=['.','shafii']; sys.dont_write_bytecode=True
from cities import CITY; from extra import EXTRA; from names import fold
R='source/shafii/read/'; XY=json.load(open('coords.json',encoding='utf8'))
G=json.load(open('source/src/places.json',encoding='utf8'))['features']; IX=collections.defaultdict(list)
f=lambda s:re.sub(r'^ال','',fold(s).replace(' ',''))
for x in G:
    d=x['properties']['althurayyaData']; n=d['names']; a=n['ara']; e=n['eng']
    for s in {f(s) for k in('common','common_other','search') for s in re.split('[،,]',a.get(k) or '') if s.strip()}: IX[s].append((e.get('translit') or e.get('common') or e.get('search'),[round(c,3) for c in x['geometry']['coordinates']],d.get('region_URI','')))
T=open(R+'reports.md',encoding='utf8').read(); AR=json.load(open(R+'towns.json',encoding='utf8'))
for l in re.findall(r'^- keys?:? ?(.*)$',T,re.M):
    for m in re.finditer(r"([a-z][a-z:\-]+)(?: =)? ([\u0600-\u06ff][\u0600-\u06ff ]*[\u0600-\u06ff])(?: \(([^)]*)\))?",l): AR.setdefault(m[1],(m[2],m[3] or ''))
for l in '''mahallah المحلة|isna إسنا|sinjar سنجار|safad صفد|panjdih بنج ديه|asyut أسيوط|rum-konya قونية|hebron الخليل|karak الكرك|giza الجيزة|bayda البيضاء|khuy خوي|bilbays بلبيس|aswan أسوان|khilat خلاط|sariyah سارية|arghiyan أرغيان|ashmum أشموم|taizz تعز|istakhr إصطخر|firuzabad فيروزآباد|xativa شاطبة|qina قنا|busra بصرى|latakia اللاذقية|kazarun كازرون|abyar أبيار|nabulus نابلس|zafaraniyyah الزعفرانية|buwayt بويط|khabushan خبوشان|uman عمان|quhistan قهستان|jil جيل|barin بارين|bulqinah بلقينة|tur الطور|baradan البردان|burjand بيرجند|iskandariyyah-dijlah الإسكندرية|hajar-yaman الهجر|isbanikath أسبانيكث|martan مرتان|raari رعارع|shawafi الشوافي'''.split('|'): k,a=l.split(' ',1); AR.setdefault(k,(a,''))
if __name__=='__main__':
    n=collections.Counter(c['city'] for d in('out','out2') for g in glob.glob(R+d+'/b*.json') for x in json.load(open(g,encoding='utf8')) for k in('diedCity','homes','stays','seen') for c in x.get(k,[]))
    json.dump(AR,open(R+'towns.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    for k,v in n.most_common():
        if k in EXTRA or k in CITY and k in XY: continue
        a=AR.get(k,('?','')); print(k,v,a[0],'|',a[1][:34],'|','; '.join(f'{c[0]} {c[1]} {c[2][:9]}' for c in IX.get(f(a[0]),[])[:4]))
