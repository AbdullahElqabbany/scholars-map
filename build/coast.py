# Natural Earth 1:50m (public domain) -> geo.json:  python coast.py <folder with land.json, lakes.json, rivers.json>
# fine detail over the Muslim world, coarse outside it, wide enough for any screen shape
import json,math,os,sys
S=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); rd=lambda n:json.load(open(f'{S}/{n}.json',encoding='utf8'))['features']
KX=math.cos(math.radians(29)); BOX=(-60,-52,125,84)
near=lambda p:1 if -19<p[0]<82 and -13<p[1]<50 else .22
def clip(ring,box):
    x0,y0,x1,y1=box
    def cut(P,ins,mid):
        o=[]
        for a,b in zip([P[-1]]+P[:-1],P):
            if ins(a)!=ins(b): o.append(mid(a,b))
            if ins(b): o.append(b)
        return o
    ix=lambda v:lambda a,b:(v,a[1]+(b[1]-a[1])*(v-a[0])/(b[0]-a[0])); iy=lambda v:lambda a,b:(a[0]+(b[0]-a[0])*(v-a[1])/(b[1]-a[1]),v)
    for ins,mid in((lambda p:p[0]>=x0,ix(x0)),(lambda p:p[0]<=x1,ix(x1)),(lambda p:p[1]>=y0,iy(y0)),(lambda p:p[1]<=y1,iy(y1))):
        ring=cut(ring,ins,mid)
        if not ring: return []
    return ring
def thin(p,e):
    keep={0,len(p)-1}; todo=[(0,len(p)-1)]
    while todo:
        i,j=todo.pop(); a,b=p[i],p[j]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); m=k=0
        for q in range(i+1,j):
            c=p[q]; d=(abs(dy*(c[0]-a[0])-dx*(c[1]-a[1]))/L if L else math.hypot(c[0]-a[0],c[1]-a[1]))*near(c)
            if d>m: m,k=d,q
        if m>e: keep.add(k); todo+=[(i,k),(k,j)]
    return [p[i] for i in sorted(keep)]
pr=lambda p:f"{p[0]*KX:.2f} {-p[1]:.2f}"
def ring(r,e):
    r=clip([tuple(q[:2]) for q in r],BOX)
    if len(r)<4: return ''
    h=len(r)//2; s=thin(r[:h+1],e)[:-1]+thin(r[h:]+[r[0]],e)[:-1]; xs=[q[0] for q in s]; ys=[q[1] for q in s]
    if len(s)<3 or (max(xs)-min(xs))*(max(ys)-min(ys))<(.02 if near(s[0])==1 else .8): return ''
    return 'M'+'L'.join(map(pr,s))+'Z'
polys=lambda g:g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
land=''.join(ring(r,.035) for f in rd('land') for p in polys(f['geometry']) for r in p)
lakes=''.join(ring(p[0],.04) for f in rd('lakes') if f['properties'].get('name') in('Caspian Sea','Aral Sea','Lake Urmia','Lake Van','Van Gölü','Daryācheh-ye Orūmīyeh') for p in polys(f['geometry']))
old=json.load(open(HERE+'/geo.json',encoding='utf8')) # lakes and rivers did not change
json.dump(dict(land=land,lakes=old['lakes'],rivers=old['rivers'],kx=KX),open(HERE+'/geo.json','w')); print('land',len(land)//1024,'KB')
