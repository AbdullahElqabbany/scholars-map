# Towns the books date to one and the same year. The map keeps one town a year, so without this only the last of them would be left.
import collections
def share(runs,stays,of,order=None,only=None):
    """runs [what, first year, last year, all that falls in it] -> the same with the exact start and end added. Towns that share a year each get a part of it, in the order the books name them;
    order {year: [towns]} is for the few where the books name them in another order. only(stay) says which stays may be added"""
    out=[[*r,r[1],r[2]+1] for r in runs]; late=collections.defaultdict(list)
    for k,s in enumerate(stays):
        r=next((r for r in out if r[1]<=s['from']<=r[2]),None)
        if r and of(r[0])!=s['city'] and not any(('s',k) in q[3] for q in out) and (only is None or only(s)) and s['city'] not in [stays[j]['city'] for j in late[s['from']]]: late[s['from']].append(k)
    for y,ks in sorted(late.items()):   # what falls in the last year of the stay before is part of that stay
        for i,r in enumerate(out[1:],1):
            for k in [k for k in ks if r[1]==y and of(out[i-1][0])==stays[k]['city']]: ks.remove(k); out[i-1][3].append(('s',k))
        if not ks: continue
        j=next(j for j,r in enumerate(out) if r[4]<=y<r[5] or r[1]==y); q=out[j]; new=[]
        here=lambda e:e[0]!='s' or stays[e[1]]['from']>=y   # what is left of a longer stay once he is back
        if q[1]<y: new.append([q[0],q[1],y-1,[e for e in q[3] if e[0]!='s' or stays[e[1]]['from']<y] or [q[0]],q[4],y]); ev=[e for e in q[3] if here(e)] or [q[0]]; q=[ev[0],y,q[2],ev,y,q[5]]
        row=[[('s',k),y,y,[('s',k)]] for k in ks]+[q[:4]]
        if order and str(y) in order: way=order[str(y)]; row.sort(key=lambda r:way.index(of(r[0])))
        n=len(row); cut=[round(y+i/n,2) for i in range(n)]+[y+1]
        for i,r in enumerate(row): new.append([r[0],r[1],r[2] if i==n-1 else y,r[3],cut[i],(q[5] if i==n-1 else cut[i+1])])
        out[j:j+1]=new
    return out
