# chooses between the books by fixed rules, in order; every choice carries the rule that made it
import collections
NAMES=dict(shirazi='al-Shirazi',salah='Ibn al-Salah',dhahabi='al-Dhahabi',subki='al-Subki',isnawi='al-Isnawi',kathir='Ibn Kathir',mulaqqin='Ibn al-Mulaqqin',shuhba='Ibn Qadi Shuhbah')
AGE=['shirazi','salah','dhahabi','subki','isnawi','kathir','mulaqqin','shuhba']   # by when the author lived
# earlier writers the seven quote, with the year each passed away: a report from someone nearer the scholar's own time counts for more
SOURCE={'al-Hakim':405,'al-Khatib':463,"Ibn al-Sam'ani":562,"al-Sam'ani":562,"'Abd al-Ghafir":529,'Ibn Yunus':347,'al-Daraqutni':385,'Shiruyah':509,"Ibn 'Asakir":571,'Ibn al-Najjar':643,'al-Mundhiri':656,'Abu Shamah':665,'Ibn Khallikan':681,'al-Birzali':739,'al-Dhahabi':748,'Ibn al-Dubaythi':637,'Ibn Batish':655,"al-Rafi'i":623,'al-Nawawi':676,'Ibn al-Jawzi':597,'al-Silafi':576}
# how rarely a book stands alone against two or more that agree with each other, best first (measured by rely.py)
RANK=['salah','dhahabi','subki','isnawi','shuhba','kathir','mulaqqin','shirazi']
def and_(L): L=list(dict.fromkeys(L)); return L[0] if len(L)==1 else ', '.join(L[:-1])+' and '+L[-1]
DAYS=['Sat','Sun','Mon','Tue','Wed','Thu','Fri']
def fits(y,c):
    """does the weekday of this claim fall on its day and month in year y? one day either way, since months began by sighting the moon"""
    n=(y-1)*354+(11*y+3)//30+sum(30 if m%2 else 29 for m in range(1,c['month']))+c['day']
    w=(n+5)%7   # 1 Muharram 1 AH was a Friday (16 July 622)
    return min((w-DAYS.index(c['week']))%7,(DAYS.index(c['week'])-w)%7)<=1
def weave(a,b):
    """the cities of two readings in one order: a keeps its own, and a city that only b has goes in front of the next one both have"""
    r=list(dict.fromkeys(a)); at=len(r)
    for c in reversed(list(dict.fromkeys(b))):
        if c in r: at=r.index(c)
        else: r.insert(at,c)
    return r
def year(claims,book,knew=(),cls={}):
    """claims: [{y,e,q,about,how,by,slip,month}]; book: entry -> book; knew: entries whose author met him; cls: entry -> span of years of the book's own class.
    -> dict(y, use=claim, rule, why, others=[claims])"""
    C=[dict(c,b=book(c['e'])) for c in claims]
    if not C: return None
    def out(y,rule,why):
        mine=[c for c in C if c['y']==y]
        use=max(mine,key=lambda c:(not c.get('slip'),c.get('how') in(None,'prefers'),not c.get('about'),bool(c.get('month')),bool(c.get('by')),-AGE.index(c['b'])))
        return dict(y=y,use=use,rule=rule,why=why,others=[c for c in C if c['y']!=y],agree=sorted({c['b'] for c in mine},key=AGE.index))
    if len({c['y'] for c in C})==1: return out(C[0]['y'],0,'')
    who=lambda L:and_([NAMES[c['b']] for c in L])
    # 1. a slip of the copy: outside the class the same book puts him in, or marked by the reader
    slip=[c for c in C if c.get('slip') or c['e'] in cls and not c.get('how') and not cls[c['e']][0]-1<=c['y']<=cls[c['e']][1]+1]
    L=[c for c in C if c not in slip] or C
    if len({c['y'] for c in L})==1: return out(L[0]['y'],1,f"{'The year' if len(slip)==1 else 'The other years'} printed in {who(slip)} cannot be what was meant.")
    # 2. an author who weighs the two and says which is right; the last to do so had the others before him
    rej={c['y'] for c in L if c.get('how')=='rejects'}
    pref=[c for c in L if c.get('how')=='prefers']
    if pref:
        c=max(pref,key=lambda c:AGE.index(c['b'])); return out(c['y'],2,f"{who([c])} knew of both and says {c['y']} is the right one.")
    if rej and any(c['y'] not in rej for c in L):
        w=[c for c in L if c.get('how')=='rejects']; L=[c for c in L if c['y'] not in rej]
        if len({c['y'] for c in L})==1: return out(L[0]['y'],2,f"{who(w)} knew of the other and {'says' if len({c['b'] for c in w})==1 else 'say'} it is a mistake.")
    # 3. an author who knew him
    k=[c for c in L if c['e'] in knew and not c.get('how') and not c.get('about')]
    if k and len({c['y'] for c in k})==1: return out(k[0]['y'],3,f"{who(k)} knew him.")
    # what an author only passes on beside his own statement steps back
    own=[c for c in L if c.get('how')!='other'] or L
    # 4. the more exact date: letters spelled out, then one with its day, then a plain year, then a rough one
    sp=[c for c in own if c.get('spelled')]
    if sp and len({c['y'] for c in sp})==1: return out(sp[0]['y'],4,f"{who(sp)} {'spells' if len(sp)==1 else 'spell'} out the letters of the number, so it cannot be misread.")
    dy=[c for c in own if c.get('day') and c.get('month') and not c.get('about') and (not c.get('week') or fits(c['y'],c))]
    if dy and len({c['y'] for c in dy})==1: return out(dy[0]['y'],4,f"{who(dy)} {'gives' if len({c['b'] for c in dy})==1 else 'give'} it with its day and month, the other year stands alone.")
    ex=[c for c in own if not c.get('about')]
    if ex and len(ex)<len(own):
        own=ex
        if len({c['y'] for c in own})==1: return out(own[0]['y'],4,'The other year is only approximate.')
    # 5. the earliest named source
    src={}
    for c in ([c for c in L if not c.get('about')] or L):   # also one an author only passes on; a writer cannot report what came after him
        if SOURCE.get(c.get('by'),0)>=c['y']-1: src.setdefault(c['y'],[]).append((SOURCE[c['by']],c['by']))
    if src:
        first=min(min(v) for v in src.values()); ys=[y for y,v in src.items() if min(v)==first]
        rest=[min(v)[0] for y,v in src.items() if y not in ys]
        if len(ys)==1 and (not rest or min(rest)-first[0]>=40): return out(ys[0],5,f"It goes back to {first[1]}, the earliest source named.")
    # 6. the calendar: the day of the week falls on that day of the month in one of the years and in no other
    ds=[c for c in C if c.get('week') and c.get('month') and c.get('day')]
    if ds:
        ys={c['y'] for c in own}; ok={y for y in ys if any(fits(y,c) for c in ds)}
        if len(ok)==1 and len(ys)>1: y=ok.pop(); c=next(c for c in ds if fits(y,c)); return out(y,6,f"{who([c])} names the day of the week, and it falls on that date in {y} only.")
    # 7. more books; books that quote the same earlier source count once
    n=collections.defaultdict(set)
    for c in own: n[c['y']].add('dhahabi' if c.get('by')=='al-Dhahabi' else c.get('by') or c['b'])
    o=sorted(n.items(),key=lambda x:-len(x[1]))
    if len(o)==1: return out(o[0][0],7,'The other year is only passed on beside it.')
    if len(o[0][1])>len(o[1][1]): return out(o[0][0],7,f"{who([c for c in own if c['y']==o[0][0]])} agree on it.")
    # 8. still open: the book whose dates most often match the others, and the page says it is disputed
    c=min(own,key=lambda c:RANK.index(c['b'])); return dict(out(c['y'],8,f"The books differ and none settles it. The map follows {who([c])}."),open=True)
def place(claims,book,knew=()):
    """the city of passing away, by the same order as far as it applies: an author who knew him, then more books, then the most reliable book"""
    C=[dict(c,b=book(c['e'])) for c in claims]
    if not C: return None
    def out(k,rule,why):
        mine=[c for c in C if c['city']==k]; seen=set(); return dict(city=k,use=min(mine,key=lambda c:AGE.index(c['b'])),rule=rule,why=why,all=C,others=[c for c in C if c['city']!=k and not(c['city'] in seen or seen.add(c['city']))])
    n=collections.defaultdict(set)
    for c in C: n[c['city']].add(c['b'])
    if len(n)==1: return out(C[0]['city'],0,'')
    who=lambda L:and_([NAMES[b] for b in sorted(L,key=AGE.index)])
    k={c['city'] for c in C if c['e'] in knew}
    if len(k)==1: k=k.pop(); return out(k,3,f"{who({c['b'] for c in C if c['e'] in knew})} knew him.")
    o=sorted(n.items(),key=lambda x:-len(x[1]))
    if len(o[0][1])>len(o[1][1]): return out(o[0][0],7,f'{who(o[0][1])} agree on it.')
    c=min(C,key=lambda c:RANK.index(c['b'])); return out(c['city'],8,f"The books differ and none settles it. The map follows {who({c['b']})}.")
