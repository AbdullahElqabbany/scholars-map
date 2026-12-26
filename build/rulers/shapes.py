# al-Thurayya places + their classical provinces -> one smooth shape per province, in map units (x = lon*kx, y = -lat)
import json,sys,collections,math,time
W,PL,GEO,OUT=sys.argv[1:5]; KX=json.load(open(GEO,encoding='utf8'))['kx']; t0=time.time()
def unit(r,lon,lat,name=''):
    if r=='Andalus_RE': return 'andalus-upper' if lat>=39.55 else 'granada' if lat<37.75 and lon>-5.2 else 'andalus'
    if r=='Maghrib_RE': return 'far-maghrib' if lon<-1.6 else 'central-maghrib' if lon<7.6 else 'ifriqiyah'
    if r=='Siqiliyya_RE': return 'sicily'
    if r=='Barqa_RE': return None if lat<29.6 else 'ifriqiyah' if lon<17.5 else 'barqah'
    if r=='Misr_RE': return 'egypt' if lat>=23.3 else None
    if r=='Sham_RE': return 'aleppo' if lat>=34.15 else 'filastin' if lon<35.62 or (lat<32.2 and lon<35.6) else 'damascus'
    if r=='Aqur_RE': return 'jazirah-west' if lon<40.9 else 'mosul'
    if r=='BadiyatArab_RE': return 'damascus' if lon<40.2 else 'iraq'
    if r=='JaziratArab_RE': return 'oman' if lon>=53 else 'najd' if lon>=43.2 else 'hijaz'
    if r=='Yaman_RE': return 'yemen'
    if r=='Iraq_RE': return 'iraq'
    if r=='Khuzistan_RE': return 'khuzistan'
    if r=='Jibal_RE': return 'jibal'
    if r=='Mafaza_RE': return 'jibal' if lon<56 else 'nishapur' if lat>32.5 else 'kirman'
    if r=='Fars_RE': return 'fars'
    if r=='Kirman_RE': return 'kirman'
    if r=='Rihab_RE': return 'adharbayjan'
    if r=='Daylam_RE': return 'daylam'
    if r=='Sijistan_RE': return 'ghaznah' if lon>=65.2 else 'sijistan'
    if r=='Khurasan_RE': return 'ghaznah' if lon>=67.3 and lat<35.6 else 'nishapur' if lon<61.1 else 'khurasan-east'
    if r=='Mawarannahr_RE': return 'khwarazm' if lon<62.3 and lat>40 else 'transoxiana'
    if r=='Sind_RE': return 'sind' if 23.2<=lat and lon<73.2 else None
    return None
pts=[]
for f in json.load(open(PL,encoding='utf8'))['features']:
    a=f['properties']['althurayyaData']; lon,lat=f['geometry']['coordinates']
    if a.get('coord_certainty')!='certain' and a['top_type'] not in('metropoles','capitals','towns'): continue
    if a['top_type'] in('waters','sites_water','seas'): continue
    u=unit(a.get('region_URI'),lon,lat)
    if u is None and a.get('region_URI')=='Barqa_RE': continue
    pts.append((lon*KX,-lat,u))
# lands beside the map's provinces that stay plain
for lon,lat in [(33.2,35.1),(24.8,35.2),*[(x,27.6) for x in range(-12,24,2)],(23,28),(24.5,26.5),(25.5,24.5),(27.5,22),(30,21),(32,20.6),(34,20.4),(36,20.4),(60,46),(64,46.5),(9,40),(9,42),(16.3,39),(17,40.5),(32.5,37.4),(34.6,38.6),(30,36.8),(29,38.5),(36.5,39.6),(38.5,40.2),(36.5,41),(40.5,40.8),(33,41),(-5.5,42.9),(-8,43),(-2.5,42.9),(0.5,42.7),(-8.3,41.9),(2.5,42.6),(39,15),(38,17.5),(37.3,20),(40.5,14),(42.8,11.6),(45,11),(49,11.5),(42.5,42.6),(44.5,42.9),(47,43.2),(56,42),(54,42),(52,44),(60,45),(66,45),(70,45),(75,39),(75.500,37),(75,35),(76,32),(76,29),(75.500,26),(74.500,24),(74,22),(22.5,37.5),(20,26)]: pts.append((lon*KX,-lat,None))
S=.25; X0,X1,Y0,Y1=-11*KX,77*KX,-46.5,-11.0; nx=int((X1-X0)/S)+1; ny=int((Y1-Y0)/S)+1
b=collections.defaultdict(list)
for p in pts: b[int(p[0]//1),int(p[1]//1)].append(p)
def near(x,y):
    best=(9e9,None)
    for r in range(0,5):
        for i in range(-r,r+1):
            for j in range(-r,r+1):
                if max(abs(i),abs(j))!=r: continue
                for p in b.get((int(x//1)+i,int(y//1)+j),()):
                    d=(p[0]-x)**2+(p[1]-y)**2
                    if d<best[0]: best=(d,p[2])
        if best[0]<r*r: break
    return best
FAR={'najd':3.6,'hijaz':2.6,'oman':2.6,'jibal':2.2,'kirman':2.0,'egypt':3.4,'barqah':3,'ifriqiyah':3,'central-maghrib':3,'far-maghrib':2.6,'iraq':2.4,'damascus':2.4,'transoxiana':2.6,'khwarazm':2.8,'sind':2.4,'nishapur':2.6,'khurasan-east':2.6,'sijistan':2.6,'daylam':2.6,'yemen':2.6,'adharbayjan':2,'andalus':2.4,'andalus-upper':2}
g=[[None]*nx for _ in range(ny)]
for j in range(ny):
    for i in range(nx):
        d,u=near(X0+i*S,Y0+j*S); g[j][i]=u if u and d<=FAR.get(u,1.7)**2 else None
for _ in range(9):   # even out the edges
    h=[r[:] for r in g]
    for j in range(3,ny-3):
        for i in range(3,nx-3):
            if g[j][i]==g[j-3][i]==g[j+3][i]==g[j][i-3]==g[j][i+3]: continue
            c=collections.Counter(g[a][q] for a in range(j-3,j+4) for q in range(i-3,i+4)); m=c.most_common(1)[0]
            if m[1]>=22: h[j][i]=m[0]
    g=h
# the coast of Mahrah and Zafar has no place in the list, and would be left as a gap between Yemen and Oman.
# It is filled after the points for the names are fixed, so the names stay where they are
g0=[r[:] for r in g]
for j in range(ny):
    for i in range(nx):
        if g[j][i] is None:
            d,u=min((math.hypot(lon*KX-X0-i*S,-lat-Y0-j*S),u) for lon,lat,u in [(51.2,16.4,'yemen'),(52.8,17.2,'yemen'),(54.4,17.8,'oman'),(55.8,18.6,'oman'),(57.2,19.8,'oman')])
            if d<1.9: g[j][i]=u
def rings(u):
    nxt=collections.defaultdict(list)
    for j in range(ny):
        for i in range(nx):
            if g[j][i]!=u: continue
            if j==0 or g[j-1][i]!=u: nxt[i,j].append((i+1,j))
            if i==nx-1 or g[j][i+1]!=u: nxt[i+1,j].append((i+1,j+1))
            if j==ny-1 or g[j+1][i]!=u: nxt[i+1,j+1].append((i,j+1))
            if i==0 or g[j][i-1]!=u: nxt[i,j+1].append((i,j))
    out=[]
    while nxt:
        s=next(iter(nxt)); r=[s]; c=s
        while True:
            n=nxt[c].pop()
            if not nxt[c]: del nxt[c]
            if n==s: break
            r.append(n); c=n
        out.append(r)
    return out
def smooth(r):
    P=[(X0+(a-.5)*S,Y0+(q-.5)*S) for a,q in r]
    for _ in range(5): P=[((P[k-1][0]+2*P[k][0]+P[(k+1)%len(P)][0])/4,(P[k-1][1]+2*P[k][1]+P[(k+1)%len(P)][1])/4) for k in range(len(P))]
    return P
def dp(P,e):
    if len(P)<3: return P
    a,z=P[0],P[-1]; L=math.hypot(z[0]-a[0],z[1]-a[1]) or 1e-9; m=0;k=0
    for i in range(1,len(P)-1):
        d=abs((z[0]-a[0])*(a[1]-P[i][1])-(a[0]-P[i][0])*(z[1]-a[1]))/L
        if d>m: m,k=d,i
    return [a,z] if m<e else dp(P[:k+1],e)[:-1]+dp(P[k:],e)
area=lambda P:abs(sum(P[k-1][0]*P[k][1]-P[k][0]*P[k-1][1] for k in range(len(P))))/2
res={}
for u in sorted({c for r in g for c in r if c}):
    d='';tot=0
    for r in rings(u):
        P=smooth(r); ar=area(P)
        if ar<1.3 and u!='sicily': continue
        h=len(P)//2; Q=dp(P[:h+1],.035)[:-1]+dp(P[h:]+P[:1],.035)[:-1]; tot+=ar
        d+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in Q)+'Z'
    # quiet inner points where a name can stand, deepest first
    inn=[]
    for j in range(ny):
        for i in range(nx):
            if g0[j][i]!=u: continue
            k=1
            while k<14 and all(0<=j+dj*k<ny and 0<=i+di*k<nx and g0[j+dj*k][i+di*k]==u for dj,di in((0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1))): k+=1
            inn.append((k,X0+i*S,Y0+j*S))
    inn.sort(reverse=True); pick=[]
    for k,x,y in inn:
        if k<2 or len(pick)>=14: break
        if all(math.hypot(x-a,y-q)>1.2 for a,q in pick): pick.append((round(x,2),round(y,2)))
    res[u]=dict(d=d,p=pick)
adj=sorted({tuple(sorted((g[j][i],g[j+a][i+b]))) for j in range(ny-5) for i in range(nx-5) for a,b in((0,1),(1,0),(0,4),(4,0)) if g[j][i] and g[j+a][i+b] and g[j][i]!=g[j+a][i+b]})
json.dump(adj,open(OUT.replace('shapes','near'),'w'))
json.dump(res,open(OUT,'w',encoding='utf8'),separators=(',',':'))
print(len(res),'provinces',len(json.dumps(res))//1024,'KB',round(time.time()-t0,1),'s'); print({k:len(v['p']) for k,v in res.items()})
