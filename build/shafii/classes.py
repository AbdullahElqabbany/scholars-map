# the span of years each book's own chapter covers, for the entries in it -> source/shafii/out/classes.json
import json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'shafii'); sys.dont_write_bytecode=True; sys.stdout.reconfigure(encoding='utf8')
from names import words,year
O='source/shafii/out/'; E=json.load(open(O+'entries3.json',encoding='utf8')); C={}; seen={}
order=['الاولي','الثانيه','الثالثه','الرابعه','الخامسه']
cls=['الاولي','الثانيه','الثالثه','الرابعه','الخامسه','السادسه','السابعه','الثامنه','التاسعه','العاشره']
def shuhba(s):
    w=words(s); 
    if 'العشرين' in w[5:]:
        k=w.index('العشرين',5); n=order.index(w[k+1]); 
        t=w[1]; u=cls.index(t) if t in cls else None
        if 'عشره' in w[2:3]: num=10+(['الحاديه','الثانيه','الثالثه','الرابعه','الخامسه','السادسه','السابعه','الثامنه','التاسعه'].index(t))+1
        elif t=='العشرون': num=20
        elif w[2:3]==['والعشرون']: num=20+['الحاديه','الثانيه','الثالثه','الرابعه','الخامسه','السادسه','السابعه','الثامنه','التاسعه'].index(t)+1
        else: num=u+1
        a=301+(num-3)*20; assert (a-1)//20%5==n,(s,num,a,n); return a,a+19
def kathir(s,u):
    w=words(u); Y=[]; k=0
    while k<len(w):
        if w[k] in('سنه','راس','اخر') and k+1<len(w):
            y=year(w[k+1:k+8])
            if y: Y.append((y[0],y[2])); k+=1+y[1]; continue
        k+=1
    if len(Y)<2: return None
    (a,ca),(b,cb)=Y[0],Y[-1]; 
    if not cb: b=a//100*100+b if b<100 else b
    if not ca: a=b//100*100+a if (b//100*100+a)<=b else b//100*100-100+a
    return a,b
for e in E:
    c=None
    if e['b']=='shuhba': c=shuhba(e['sec'])
    if e['b']=='kathir': c=kathir(e['sec'],e['sub'])
    if e['b']=='subki':
        s=e['sec']
        c=(401,500) if 'الأربعمائة' in s else (501,600) if 'الخمسمائة' in s else (601,700) if 'الستمائة' in s else (701,771) if 'السبعمائة' in s else None
    if c: C[e['i']]=c; seen.setdefault((e['b'],c),[]).append(e)
json.dump(C,open(O+'classes.json','w')); out=0
for (b,c),v in seen.items():
    bad=[(x['num'],x['d']) for x in v if x['d'] and not any(c[0]-1<=d<=c[1]+1 for d in x['d'])]; out+=len(bad); print(b,c,len(v),'year outside the class:',bad[:6])
print(len(C),'entries with a class;',out,'with only a year outside it')
