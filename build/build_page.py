import sys,json
b=sys.argv[1]; rd=lambda f:open(b+f,encoding='utf8').read()
esc=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
h=rd('/build/template.html').replace('/*DATA*/',esc(json.loads(rd('/data.json')))).replace('/*GEO*/',esc(json.loads(rd('/build/geo.json'))))
open(b+'/index.html','w',encoding='utf8',newline='\n').write(h); print(len(h)//1024,'KB')
