# the extent of Islam by year -> extent.json: one smooth area for each span of years, filled faint green under the states, in map units (x = lon*kx, y = -lat)
# Lands under Muslim rule, and coasts where Muslims had settled towns. Approximate on purpose: whole provinces, joined and rounded.
# python extent.py   (needs shapely)
import json,os,re,math
from shapely.geometry import Polygon,MultiPolygon,LineString
from shapely.ops import unary_union
os.chdir(os.path.dirname(os.path.abspath(__file__)))
KX=json.load(open('../geo.json',encoding='utf8'))['kx']; SH=json.load(open('shapes.json',encoding='utf8'))
# province of shapes.json: first year, and the year it was lost
OWN={'hijaz':(11,),'najd':(11,),'oman':(11,),'yemen':(11,),'damascus':(16,),'filastin':(16,),'aleppo':(16,),'iraq':(16,),'khuzistan':(20,),'jazirah-west':(20,),'mosul':(20,),'egypt':(20,),'barqah':(23,),'jibal':(23,),'adharbayjan':(23,),
 'fars':(31,),'kirman':(31,),'sijistan':(31,),'nishapur':(31,),'khurasan-east':(31,),'ifriqiyah':(50,),'central-maghrib':(84,),'far-maghrib':(93,),'andalus':(93,646),'andalus-upper':(93,512),'granada':(93,),'transoxiana':(93,),'khwarazm':(93,),'sind':(93,),'daylam':(144,),
 'sicily':(212,484),'ghaznah':(258,)}
# lands beyond those provinces, (lon, lat); a line with a width is a coast or a road
MORE=[
 (11,None,'the coast of Mahrah and Zafar',LineString([(49.5,15.4),(52.2,16.4),(55,17.6),(57.6,19.4),(59,21.5)]),1),
 (200,None,'Zayla\' and Berbera',LineString([(43.2,11.6),(45.1,10.5),(47.5,11.0)]),.7),
 (200,None,'the Lamu coast',LineString([(42.5,-.6),(41.2,-1.9),(40.2,-2.9)]),.7),
 (400,None,'the coast from Mogadishu to Kilwa',LineString([(47.5,11.0),(50.6,11.4),(50.2,8.5),(48.2,5.0),(45.4,2.1),(42.5,-.6),(40.1,-3.1),(38.9,-6.2),(39.5,-9.0),(40.4,-11.0)]),.75),
 (684,None,'Ifat and the lands of Zayla\'',Polygon([(43.2,11.8),(41,12.2),(39.7,10.3),(40,8.8),(42.5,8.2),(46,9),(46,10.6)]),0),
 (250,None,"the Red Sea coast by 'Aydhab",LineString([(35.4,24.0),(36.3,22.2),(37.3,19.4)]),.8),
 (717,None,'Nubia',Polygon([(25,24),(33.5,24),(37.3,19.4),(35,16.6),(31,15.8),(26,15.6),(20,15.5),(20,20)]),0),
 (150,None,'Zawilah in the Fezzan',Polygon([(13,31.5),(16,31),(17,27),(15.5,24.6),(12.5,25.2),(10.5,29)]),0),
 (430,None,'the western Sahara',Polygon([(-9.5,31),(-3.5,31.5),(-4,26),(-6,20.5),(-7.5,16.8),(-12,15.8),(-16.3,15.8),(-16.6,20.5),(-15,25),(-12.8,28)]),0),
 (469,None,'Takrur, Ghana and Gao',Polygon([(-16.8,17),(-16.6,13.8),(-12,13.6),(-6,13.4),(-1,14.4),(1.4,15.2),(1.2,17.8),(-3,19),(-7,20.5),(-14,20.5)]),0),
 (480,None,'Kanem',Polygon([(12.5,26),(17,26),(18,17),(17,12.6),(13.2,12.4),(11.8,15)]),0),
 (480,None,'the central Sahara, the roads from Tadmakkah and Ayr',Polygon([(-5,31),(27,30),(29,24),(23,18.5),(15,13.4),(9,14.2),(1,15),(-5,18)]),0),
 (660,None,'Mali',Polygon([(-16.8,14),(-15.5,11.8),(-9,10.6),(-3,12),(3,13),(4.5,17),(1,20),(-6,21)]),0),
 (470,None,'the Anatolian plateau',Polygon([(43.5,39.8),(40.5,40.2),(35,40.6),(31.5,40),(30.4,38.6),(31.5,37.2),(35,37.6),(38,37),(43,37.3)]),0),
 (700,None,'western Anatolia',Polygon([(32,41.4),(29.5,40.8),(27.2,39.8),(26.6,38.4),(27.6,36.9),(30.6,36.5),(33,37)]),0),
 (349,None,'Kashghar and the Seven Rivers',Polygon([(69,43.5),(75,44),(79,42.5),(78.5,38),(75,37.4),(70,39)]),0),
 (416,None,'Lahore and the Punjab',Polygon([(70,33.6),(73.5,33.6),(75.6,31.8),(75,29.6),(71,28.6),(69,30)]),0),
 (602,None,'Delhi and the Ganges plain',Polygon([(74,31.6),(77.6,30.6),(81,28.2),(88,26.2),(89.5,24),(87.5,22.8),(82,24.4),(77,25.2),(73,26.6),(71,28)]),0),
 (710,None,'Gujarat and the Deccan',Polygon([(69,24.5),(69.2,21.4),(72.6,20.6),(73.6,16.6),(78,16.4),(80.5,18.6),(80,24),(75,27)]),0),
 (310,None,'the Bulghars on the Volga',Polygon([(47,56),(51.5,56),(52,53.6),(49,53),(46.8,54)]),0),
 (713,None,'the Golden Horde',Polygon([(34,46.4),(36,45),(39,45.6),(44,44),(47.6,43.4),(48.5,46),(52,46.8),(57,45),(62,45.4),(60,50),(53,56),(47,56),(44,50),(38,47.6)]),0)]
def prov(u):
    R=[Polygon([tuple(map(float,q.split())) for q in r.split('L')]).buffer(0) for r in re.findall(r'M([^Z]+)Z',SH[u]['d'])]
    return unary_union(R)
flat=lambda g:type(g)([(x*KX,-y) for x,y in (g.exterior.coords if g.geom_type=='Polygon' else g.coords)])
L=[(v[0],v[1] if len(v)>1 else None,prov(u)) for u,v in OWN.items()]+[(a,z,flat(g).buffer(w) if w else flat(g).buffer(0)) for a,z,_,g,w in MORE]
def outline(y):
    A=U=unary_union([g for a,z,g in L if a<=y and (z is None or y<z)])
    # join what nearly touches, round the corners, drop the holes. It keeps to the edge of the provinces, so no green shows around a state (the page covers what lies over the sea)
    U=U.buffer(1.5,quad_segs=6).buffer(-2.1,quad_segs=6).buffer(.7,quad_segs=6)|A.buffer(.04,quad_segs=2)
    G=[Polygon(p.exterior) for p in (U.geoms if U.geom_type=='MultiPolygon' else [U])]
    out=[]
    for p in unary_union(G).geoms if unary_union(G).geom_type=='MultiPolygon' else [unary_union(G)]:
        if p.area<1.2: continue
        P=list(p.simplify(.3).exterior.coords)[:-1]; n=len(P); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); f=lambda q:f'{q[0]:.1f} {q[1]:.1f}'.replace('.0','')
        s=m(P[-1],P[0]); out.append('M'+f(s)+''.join('Q'+f(P[i])+' '+f(m(P[i],P[(i+1)%n])) for i in range(n))+'Z')
    return ''.join(out)
years=sorted({v for a,z,_ in L for v in(a,z) if v})
R=[[y,outline(y)] for y in years]
json.dump(R,open('extent.json','w'),separators=(',',':')); print(len(R),'outlines',sum(len(d) for _,d in R)//1024,'KB')
