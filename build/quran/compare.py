# compares the page with the one on another branch: python quran/compare.py [origin/main]. Every scholar who was there must keep his name, years and stops
import json,subprocess,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..'); sys.stdout.reconfigure(encoding='utf8')
def page(t): i=t.index('{"k":[{'); return {p['i']:p for p in json.JSONDecoder().raw_decode(t[i:])[0]['p']}
old=page(subprocess.run(['git','show',(sys.argv[1:] or ['origin/main'])[0]+':index.html'],capture_output=True,check=True).stdout.decode()); new=page(open('index.html',encoding='utf8').read()); bad=0
for i,p in old.items():
    q=new.get(i); d=['gone'] if not q else [k for k in ('n','a','u','d','s','on','l','dc') if p.get(k)!=q.get(k)]+[k for k in ('o',) if not q[k].startswith(p[k].rstrip('. '))]+[k for k in ('v',) if q.get(k,[])[:len(p.get(k,[]))]!=p.get(k,[])]
    if d: bad+=1; print(i,p['n'],d)
print(len(old),'were there,',bad,'changed;',len(new)-len(old),'new;',sum('q' in p['t'] for p in new.values()),'on the Quran list,',sum('q' in new[i]['t'] for i in old if i in new),'of them there before')
