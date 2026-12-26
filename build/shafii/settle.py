# chooses between the books by one ranking; the card shows what every other book says
NAMES=dict(shirazi='al-Shirazi',salah='Ibn al-Salah',dhahabi='al-Dhahabi',subki='al-Subki',isnawi='al-Isnawi',kathir='Ibn Kathir',mulaqqin='Ibn al-Mulaqqin',shuhba='Ibn Qadi Shuhbah')
AGE=['shirazi','salah','dhahabi','subki','isnawi','kathir','mulaqqin','shuhba']   # by when the author lived
# the ranking: how rarely a book stands alone against two or more that agree with each other, best first (make.py counts it on every run and says so if the order no longer fits)
RANK=['dhahabi','salah','subki','isnawi','shuhba','kathir','mulaqqin','shirazi']
def and_(L): L=list(dict.fromkeys(L)); return L[0] if len(L)==1 else ', '.join(L[:-1])+' and '+L[-1]
def weave(a,b):
    """the cities of two readings in one order: a keeps its own, and a city that only b has goes in front of the next one both have"""
    r=list(dict.fromkeys(a)); at=len(r)
    for c in reversed(list(dict.fromkeys(b))):
        if c in r: at=r.index(c)
        else: r.insert(at,c)
    return r
at=lambda c:RANK.index(c['b'])
first_=lambda c:NAMES[c['b']]+"'s"
def year(claims,book,cls={}):
    """claims: [{y,e,q,about,how,by,slip}]; book: entry -> book; cls: entry -> span of years of the book's own chapter.
    -> dict(y, use=claim, rule 0 all agree / 1 only misprints differ / 2 by the ranking, why, others=[claims])"""
    C=sorted((dict(c,b=book(c['e'])) for c in claims),key=at)
    if not C: return None
    who=lambda L:and_([NAMES[c['b']] for c in L])
    # a misprint is passed over: a year outside the chapter the same book puts him in, or one the reader marked
    slip=[c for c in C if c.get('slip') or c['e'] in cls and not c.get('how') and not cls[c['e']][0]-1<=c['y']<=cls[c['e']][1]+1]
    L=[c for c in C if c not in slip] or C; slip=slip if len(L)<len(C) else []
    # what an author calls mistaken is not his date, and a lower book does not bring it back
    M=[c for c in L if c.get('how')!='rejects' and not any(r.get('how')=='rejects' and r['y']==c['y'] and at(r)<at(c) for r in L)] or L
    # an author's own statement before one he only passes on, and an exact year before an approximate one
    own=[c for c in M if c.get('how')!='other'] or M; ex=[c for c in own if not c.get('about')] or own
    top=[c for c in ex if c['b']==ex[0]['b']]; top=[c for c in top if c.get('how')=='prefers'] or top; ys={c['y'] for c in top}
    y=next((c['y'] for c in ex if c['b']!=top[0]['b'] and c['y'] in ys),top[0]['y'])   # he gives two and prefers neither: the one the next book has
    use=min((c for c in ex if c['y']==y),key=lambda c:(at(c),not c.get('month')))
    why=[]
    if slip: why.append(f"The year{'' if len({c['y'] for c in slip})==1 else 's'} printed in {who(slip)} cannot be what was meant.")
    if len({c['y'] for c in L})>1:
        up=[c for c in own if at(c)<at(use) and c['y']!=y]; no=[c for c in L if c.get('how')=='rejects' and at(c)<=at(use) and c['y']!=y]
        why.append(f"{who(up)} {'gives' if len({c['b'] for c in up})==1 else 'give'} only an approximate year, so the map takes the exact one in {who([use])}." if up else f"Of these books, the map ranks {first_(use)} first." if len({c['b'] for c in L})>1 else f"{who([use])} gives more than one date. The map takes the first." if not use.get('how')=='prefers' and not no else f"{who([use])} prefers {y}.")
    return dict(y=y,use=use,rule=2 if len({c['y'] for c in L})>1 else 1 if slip else 0,why=' '.join(why),others=[c for c in C if c['y']!=y])
def place(claims,book):
    """the city of passing away, by the same ranking; a book that names only the land steps back for one that names the city"""
    C=sorted((dict(c,b=book(c['e'])) for c in claims),key=at)
    if not C: return None
    use=next((c for c in C if not c['city'].startswith('region:')),C[0]); k=use['city']; seen=set()
    oth=[c for c in C if c['city']!=k and not(c['city'] in seen or seen.add(c['city']))]
    return dict(city=k,use=use,rule=2 if oth else 0,why=f"Of these books, the map ranks {first_(use)} first." if oth else '',all=C,others=oth)
