# the worked examples of PLAN.md, one per rule
import sys; sys.path.insert(0,__file__.rsplit('test_settle',1)[0] or '.'); sys.dont_write_bytecode=True
from settle import year
B={1:'shirazi',2:'salah',3:'subki',4:'isnawi',5:'kathir',6:'mulaqqin',7:'shuhba'}; b=B.get; c=lambda e,y,**k:dict(e=e,y=y,**k)
T=[("Abu Zur'ah",302,1,[c(3,302),c(4,302),c(5,330),c(6,302),c(7,302)],(),{5:(301,325)}),
 ('Ibn al-Haddad',344,2,[c(1,345),c(3,345),c(3,344,how='other'),c(4,344,how='prefers'),c(4,345,how='rejects',by='Abu Ishaq al-Shirazi')],(),{}),
 ('Ibn al-Firkah',729,3,[c(3,729),c(7,728)],(3,),{}),
 ('al-Arghiyani',499,4,[c(3,490,by="Ibn al-Sam'ani"),c(4,499,spelled=True),c(5,499),c(7,499,spelled=True)],(),{}),
 ('Muhammad ibn Yahya',549,5,[c(3,548),c(5,548),c(7,548),c(7,549,how='other',by="Ibn al-Sam'ani")],(),{}),
 ('Ibn al-Haddad, by the calendar',344,6,[c(1,345),c(3,345,week='Tue',month=1,day=26),c(3,344)],(),{}),
 ("Ibn al-Mu'allim",516,7,[c(3,516),c(4,516),c(6,510)],(),{}),
 ("Hassan al-Mani'i",463,4,[c(3,463,week='Fri',month=11,day=27),c(6,473)],(),{}),
 ("'Abd Allah ibn Hamid",389,8,[c(3,389,month=5),c(6,387)],(),{})]
for n,y,r,C,k,cl in T:
    o=year(C,b,k,cl); print('ok ' if (o['y'],o['rule'])==(y,r) else 'BAD',n,o['y'],'rule',o['rule'],'|',o['why'])
