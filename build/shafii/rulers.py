# rulers/rulers.json, which ends where the first map does, carried on to 851 AH -> shafii/rulers.json
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf8')
R=json.load(open('../rulers/rulers.json',encoding='utf8')); c=R['c']; clay,yellow,lilac=c['M'],c['i'],c['m']
for k,n,col in(('t','Timurids',clay),('j','Jalayirids',lilac),('z','Muzaffarids',yellow),('q','Qara Qoyunlu',c['A'])): assert k not in R['n']; R['n'][k]=n; c[k]=col
# checked against Bosworth's tables and the pages named in shafii/RULERS.md; states of a single province stay off the map, as before
MORE={'iraq':'j740 q814','jibal':'z758 t795','fars':'z754 t795','kirman':'z741 t795','khuzistan':'j740 t795 j811 t825','adharbayjan':'j761 t788 q810','mosul':'j766 q785 t803 q808','nishapur':'t783','khurasan-east':'t783','sijistan':'t785','ghaznah':'t794','daylam':'t794',
 'transoxiana':'t771','khwarazm':'-762 t781 m808 t815','central-maghrib':'-749 a753 -760'}
for u,s in MORE.items():
    T=R['t'][u]
    for x in s.split():
        y=int(x[1:]); k='' if x[0]=='-' else x[0]
        if T[-1][0]==y: T.pop()
        assert T[-1][0]<y,(u,x); T.append([y,k])
json.dump(R,open('rulers.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
who=lambda u,y:next((k for f,k in reversed(R['t'][u]) if f<=y),'')
near=[x for x in json.load(open('../rulers/near.json')) if x[0] in R['t'] and x[1] in R['t']]
print('neighbours in one colour:',sorted({(a,b,who(a,y),who(b,y)) for y in range(740,852) for a,b in near if who(a,y)!=who(b,y) and who(a,y) and who(b,y) and c[who(a,y)]==c[who(b,y)]}))
