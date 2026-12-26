# one worked example for each part of the ranking in PLAN.md
import sys; sys.path.insert(0,__file__.rsplit('test_settle',1)[0] or '.'); sys.dont_write_bytecode=True
from settle import year,place
B={0:'dhahabi',1:'shirazi',2:'salah',3:'subki',4:'isnawi',5:'kathir',6:'mulaqqin',7:'shuhba'}; b=B.get; c=lambda e,y,**k:dict(e=e,y=y,**k)
# name, year, rule (0 agree, 1 misprint, 2 ranking), entry quoted, claims, chapters
T=[('all agree, the highest is quoted',463,0,3,[c(6,463),c(3,463),c(4,463)],{}),
 ("al-Za'farani: al-Dhahabi first",260,2,0,[c(4,249,by="Ibn al-Sam'ani"),c(4,266),c(0,260),c(3,260),c(1,260)],{}),
 ("Abu Zur'ah: a year outside the book's own chapter",302,1,3,[c(3,302),c(4,302),c(5,330),c(6,302),c(7,302)],{5:(301,325)}),
 ('a misprint in the highest book',302,1,3,[c(0,502,slip='x'),c(3,302)],{}),
 ('Ishaq: exact before approximate',166,2,3,[c(0,161,about=True),c(3,166)],{}),
 ('only approximate years: the ranking',386,2,2,[c(4,405,about=True),c(2,386,about=True)],{}),
 ('al-Baghawi: the higher book, though a lower one weighs both',528,2,2,[c(2,528),c(2,529,how='other'),c(3,529,how='prefers'),c(3,528,how='other')],{}),
 ('one author who prefers one of his two',344,2,4,[c(4,345),c(4,344,how='prefers')],{}),
 ("Badr al-Din al-Subki: two years in one book, the next book decides",736,2,7,[c(7,734),c(7,735),c(7,736),c(6,736)],{}),
 ('two years in one book and no other book: the first',734,2,7,[c(7,734),c(7,735)],{}),
 ('Ibn al-Qalyubi: a year the higher author calls mistaken does not come back',691,2,3,[c(3,689,how='rejects'),c(3,691,about=True),c(4,689),c(6,689)],{}),
 ('a lower book does not overrule a higher one',758,2,3,[c(3,758),c(7,757,how='prefers'),c(7,758,how='rejects')],{}),
 ('a date only passed on steps back',420,2,6,[c(3,410,how='other'),c(6,420)],{})]
bad=0
for n,y,r,e,C,cl in T:
    o=year(C,b,cl); ok=(o['y'],o['rule'],o['use']['e'])==(y,r,e) and len(o['others'])==sum(x['y']!=y for x in C); bad+=not ok; print('ok ' if ok else 'BAD',n,o['y'],'|',o['why'])
p=place([dict(e=6,city='cairo'),dict(e=3,city='region:egypt'),dict(e=4,city='fustat')],b); ok=p['city']=='fustat' and len(p['others'])==2; bad+=not ok; print('ok ' if ok else 'BAD','a city before a land',p['city'])
print(len(T)+1-bad,'of',len(T)+1,'pass'); sys.exit(bad>0)
