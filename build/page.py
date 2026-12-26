# source/index.json + geo.json + rulers/rulers.json, extent.json + template.html -> ../index.html
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
read=lambda f:open(f,encoding='utf8').read()
esc=lambda x:x.replace('</','<\\/')
data=read('source/index.json'); D=json.loads(data); end=str(D['to'])
t=read('template.html').replace('/*DATA*/',esc(data)).replace('/*GEO*/',esc(read('geo.json'))).replace('/*RULE*/',esc(read('rulers/rulers.json'))).replace('/*EXT*/',esc(read('rulers/extent.json')))
t=t.replace('LEFT people',f"{D['left']} people").replace('END AH',end+' AH').replace('max="748"',f'max="{end}"')
open('../index.html','w',encoding='utf8',newline='\n').write(t)
print(len(D['p']),'people,',len(D['c']),'places,',len(t)//1024,'KB')
